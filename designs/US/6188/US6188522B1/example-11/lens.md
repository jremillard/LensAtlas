# Projection lens, 11 elements, 10.47 mm, f/3

- lens: US6188522B1/example-11
- source: US6188522B1
- example: Example 11, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.47
- f_number: 3
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens and
projector using the same". It has 11 elements and 4 aspheric surfaces. The focal length is 10.47 mm
at f/3, with a half field of 44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.65 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.939 | 3 | 1.618 / 63.39 | element 1 |
| 2 | 19.92 | 8 | air |  |
| 3 | 85 | 3 | 1.618 / 63.39 | element 2 |
| 4 | 26.404 | 6 | air |  |
| 5 | -546.46 | 5 | 1.72825 / 28.32 | element 3 |
| 6 | -55.202 | 0.7 | air |  |
| 7 | 42.166 | 4.5 | 1.49153 / 57.15 | element 4 |
| 8 | 29.003 | 19.3 | air | asphere |
| 9 | 232.308 | 5.1 | 1.62004 / 36.6 | element 5 |
| 10 | -51.248 | 2.5 | 1.618 / 63.39 | element 6 |
| 11 | 36.607 | 1.3 | air |  |
| 12 | 27.949 | 4.5 | 1.49153 / 57.15 | element 7 |
| 13 | -535.292 | 14 | air | asphere |
| 14 | infinity | 11.5 | air | stop |
| 15 | -104.493 | 2 | 1.72825 / 28.32 | element 8 |
| 16 | 51.323 | 7.2 | 1.497 / 81.61 | element 9 |
| 17 | -20.307 | 0.7 | air |  |
| 18 | -47.862 | 3 | 1.49153 / 57.15 | element 10, asphere |
| 19 | -111.889 | 1.1 | air | asphere |
| 20 | 157.013 | 9 | 1.497 / 81.61 | element 11 |
| 21 | -20.701 | 5 | air |  |
| 22 | infinity | 24 | 1.5168 / 64.2 |  |
| 23 | infinity | 13.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -3.73898E-05 | -3.89188E-08 | -7.88803E-11 | 3.53978E-13 |
| 13 | 0 | 3.43331E-05 | 2.1333E-07 | -1.29478E-08 | 3.25558E-10 |
| 18 | 0 | -3.59321E-05 | -5.87387E-08 | 1.08756E-10 | -2.44805E-12 |
| 19 | 0 | 1.6876E-06 | 9.00341E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.47 | mm | 0.0419 | printed | lens table of Example 11 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 13.2358). The
  patent means something else, or the number was misread.
