#ifndef OPENGL_COMPAT_H
#define OPENGL_COMPAT_H

#if defined(_WIN32)
#  include <windows.h>
#  include <GL/gl.h>
#elif defined(__APPLE__)
#  include <OpenGL/gl.h>
#else
#  include <GL/gl.h>
#endif

#endif
