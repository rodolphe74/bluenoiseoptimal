cmake_minimum_required(VERSION 3.22)
project(ibnot_new LANGUAGES C CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_AUTOMOC ON)
set(CMAKE_AUTOUIC ON)

find_package(Qt6 REQUIRED COMPONENTS Widgets OpenGL OpenGLWidgets)
find_package(CGAL REQUIRED)
find_package(OpenGL REQUIRED)
find_package(SPQR CONFIG REQUIRED)
find_package(CHOLMOD CONFIG REQUIRED)

set(HDRS
    matrix/sparse_array.h matrix/sparse_matrix.h matrix/suite_sparse_qr.h
    console_color.h convex_polygon.h dialog.h domain.h enriched_segment.h
    glviewer.h grid.h line_search.h opengl_compat.h pgm.h pixel.h
    primitives.h pw_line_search.h ramp.h random.h rt2.h scene.h timer.h
    types.h util.h window.h
)

set(SRCS
    matrix/sparse_array.cpp matrix/sparse_matrix.cpp
    assign.cpp energy.cpp glviewer.cpp histogram.cpp init.cpp
    io.cpp main.cpp optimizer.cpp regularity.cpp render.cpp sites.cpp window.cpp
)

add_executable(ibnot_new ${SRCS} ${HDRS} dialog.ui ibnot.ui)
target_include_directories(ibnot_new PRIVATE .)
if(WIN32)
    target_compile_definitions(ibnot_new PRIVATE NOMINMAX)
endif()
target_link_libraries(ibnot_new PRIVATE
    Qt6::Widgets Qt6::OpenGL Qt6::OpenGLWidgets
    CGAL::CGAL OpenGL::GL
    SuiteSparse::SPQR SuiteSparse::CHOLMOD
)
