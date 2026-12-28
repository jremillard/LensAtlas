# Zoom lens, 18 elements, 10.3 to 145.5 mm, f/4.12 to 5.77

- lens: US9453993B2/example-4
- source: US9453993B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 10.3 to 145.5
- f_number: 4.12 to 5.77
- half_field_deg: 39.65 to 3.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
device, and production method for variable magnification optical system". It has 18 elements and 4
aspheric surfaces. The focal length is 10.3 to 145.5 mm at f/4.12 to 5.77, with a half field of
39.65 to 3.02 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d16 | d27 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 10.30004 | 4.12 | 39.65487 | 2.1 | 22.2385 | 3.91359 | 3.65694 | 1.26857 | 14.049344 |
| 2 | 17.99586 | 4.94 | 23.02121 | 12.12447 | 16.6322 | 2.69844 | 4.8721 | 9.13237 | 14.048946 |
| 3 | 60.49785 | 5.67 | 7.21558 | 32.02336 | 7.10168 | 3.5886 | 3.98194 | 25.54504 | 14.047475 |
| 4 | 100.4928 | 5.75 | 4.3676 | 38.52508 | 3.992 | 3.47054 | 4.1 | 27.42933 | 14.048613 |
| 5 | 145.50011 | 5.77 | 3.01679 | 41.21393 | 2.2 | 1.8 | 5.77054 | 32.19314 | 14.048159 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.2103 | 1.635 | 1.95 / 29.37 | element 1 |
| 2 | 42.8046 | 8.6432 | 1.49782 / 82.57 | element 2 |
| 3 | -200 | 0.1 | air |  |
| 4 | 42.6819 | 4.9663 | 1.816 / 46.59 | element 3 |
| 5 | 290.0414 | d5 | air |  |
| 6 | 500 | 1 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 9.6706 | 3.8612 | air |  |
| 8 | -31.634 | 1 | 1.883 / 40.66 | element 5 |
| 9 | 50.5774 | 0.386 | air |  |
| 10 | 20.2802 | 4.0969 | 1.80809 / 22.74 | element 6 |
| 11 | -12.7389 | 1 | 1.90265 / 35.73 | element 7 |
| 12 | 182.6358 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 22.0943 | 1 | 1.883 / 40.66 | element 8 |
| 15 | 12.0211 | 3.4295 | 1.59319 / 67.9 | element 9 |
| 16 | -54.4618 | d16 | air |  |
| 17 | 13.5315 | 7.0129 | 1.816 / 46.59 | element 10 |
| 18 | 20.2242 | 1 | 1.85026 / 32.35 | element 11 |
| 19 | 10.9126 | 2 | air |  |
| 20 | 18.6799 | 3.1628 | 1.5168 / 63.88 | element 12 |
| 21 | -12.1205 | 1 | 1.85026 / 32.35 | element 13 |
| 22 | -21.9214 | 1.5 | air |  |
| 23 | -2373.204 | 1 | 1.8061 / 40.71 | element 14, asphere |
| 24 | 15.4976 | 2.3426 | air |  |
| 25 | 18.1342 | 5.9256 | 1.56732 / 42.58 | element 15 |
| 26 | -8 | 1 | 1.85135 / 40.1 | element 16 |
| 27 | -22.6238 | d27 | air | asphere |
| 28 | -75.6072 | 2.0606 | 1.49782 / 82.57 | element 17 |
| 29 | -18.0744 | 1 | 1.83441 / 37.28 | element 18 |
| 30 | -25.811 | d30 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -10 | 1.14894E-05 | 2.79933E-07 | -1.11589E-08 | 1.42629E-10 | -6.4493E-13 |
| 23 | 0 | -3.10495E-05 | 4.64001E-07 | -2.52074E-09 | 1.73753E-10 | 0 |
| 27 | 0 | -5.63578E-05 | -8.97938E-08 | 1.47935E-09 | -1.36135E-11 | 0 |
| 30 | 0 | 2.81743E-05 | -2.96842E-08 | -7.80468E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.30004 | mm | 0.0412 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.04952 | mm | 0.0562 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.65487 deg, position 1 | 8 | mm | 0.16 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 17.99586 | mm | 0.072 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.04918 | mm | 0.0562 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 60.49785 | mm | 0.242 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.0479 | mm | 0.0562 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 100.4928 | mm | 0.402 | printed | TABLE-US-00004 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 14.04914 | mm | 0.0562 | printed | TABLE-US-00004 or the text next to it |
| f_5 | focal length | position 5 | 145.50011 | mm | 0.582 | printed | TABLE-US-00004 or the text next to it |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 14.04886 | mm | 0.0728 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
