# Camera lens, 11 elements, 12.284 mm, f/2.04

- lens: US8248716B2/example-6
- source: US8248716B2
- example: Example 6, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 12.284
- f_number: 2.04
- half_field_deg: 42.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Imaging optical system, and imaging
apparatus incorporating the same". It has 11 elements and 6 aspheric surfaces. The focal length is
12.284 mm at f/2.04, with a half field of 42.8 degrees. The table gives it focused at infinity and
at one near distance, to a magnification of -0.08.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d20 | d22 |
|---|---|---|---|
| 1 | infinity | 3.48469 | 15.406524 |
| 2 | 139.09 | 1.52603 | 17.365124 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.888 | 1.3 | 1.804 / 46.57 | element 1 |
| 2 | 13.3 | 2.701 | air |  |
| 3 | 30.475 | 1.3 | 1.497 / 81.54 | element 2, asphere |
| 4 | 13.514 | 3.4 | air | asphere |
| 5 | 26.549 | 3.172 | 1.84666 / 23.78 | element 3 |
| 6 | -290.74 | 0.645 | air |  |
| 7 | -54.653 | 1.2 | 1.48749 / 70.23 | element 4 |
| 8 | 12.835 | 3.088 | air |  |
| 9 | 318.454 | 1.5 | 1.84666 / 23.78 | element 5 |
| 10 | 37.885 | 0.1 | air |  |
| 11 | 12.537 | 4.305 | 1.83481 / 42.71 | element 6 |
| 12 | -23.549 | 1.2 | 1.84666 / 23.78 | element 7 |
| 13 | -73.992 | 4.623 | air |  |
| 14 | infinity | 2.481 | air | stop |
| 15 | -7.009 | 0.7 | 1.84666 / 23.78 | element 8 |
| 16 | -22.317 | 0.1 | air |  |
| 17 | 46.601 | 4.766 | 1.741 / 52.64 | element 9 |
| 18 | -12.635 | 0.1 | air |  |
| 19 | -15.255 | 2.7 | 1.80139 / 45.45 | element 10, asphere |
| 20 | -11.663 | d20 | air | asphere |
| 21 | 26.342 | 2.634 | 1.58913 / 61.14 | element 11, asphere |
| 22 | 85 | d22 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.5994E-04 | -1.1162E-06 | 5.9731E-09 | -4.8178E-12 | 0 |
| 4 | 0 | 1.3056E-04 | -6.6759E-07 | -3.3742E-09 | 6.3499E-11 | 0 |
| 19 | 0 | -4.3195E-05 | 6.1923E-07 | 2.9149E-08 | -3.7518E-10 | 0 |
| 20 | 0 | 8.1887E-05 | 7.9579E-07 | 3.024E-08 | -3.0483E-10 | 4.3914E-13 |
| 21 | 0 | -1.1919E-04 | 7.1991E-07 | 1.1393E-09 | -3.0161E-11 | 0 |
| 22 | 0 | -1.4658E-04 | 6.8761E-07 | 4.7438E-09 | -3.9115E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.284 | mm | 0.0491 | printed | lens table of Example 6 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 17.3651 | mm | 0.069 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 20 of the patent changes with the object distance. The table gives all
  printed settings.
- The patent prints the distance from the object to the image plane, 200 mm. The object distance
  from surface 1 follows from it.
