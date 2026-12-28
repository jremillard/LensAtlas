# Camera lens, 16 elements, 24.7 mm, f/3.47

- lens: US11314066B2/example-7
- source: US11314066B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.7
- f_number: 3.47
- half_field_deg: 42.97
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NIKON CORPORATION from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 16 elements and 3
aspheric surfaces. The focal length is 24.7 mm at f/3.47, with a half field of 42.97 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.97 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.2611 | 2 | 1.85 / 27.03 | element 1 |
| 2 | 66.9538 | 6.897 | 1.59319 / 67.9 | element 2 |
| 3 | -677.5498 | 0.2 | air |  |
| 4 | 107.1491 | 4.136 | 1.618 / 63.34 | element 3 |
| 5 | 9353.197 | 2.002 | air |  |
| 6 | -150.8738 | 2 | 1.90265 / 35.72 | element 4, asphere |
| 7 | 25.5606 | 4.779 | air |  |
| 8 | -260.6181 | 1 | 1.816 / 46.59 | element 5 |
| 9 | 86.2883 | 0.2 | air |  |
| 10 | 41.4737 | 5.687 | 1.84666 / 23.78 | element 6 |
| 11 | -48.7116 | 1 | 1.816 / 46.59 | element 7 |
| 12 | 54.7043 | 37.63 | air |  |
| 13 | infinity | 0.2 | air | stop |
| 14 | 44.168 | 2.899 | 1.7725 / 49.62 | element 8 |
| 15 | -280.6415 | 0.2 | air |  |
| 16 | 27.1646 | 4.022 | 1.59319 / 67.9 | element 9 |
| 17 | -146.4206 | 1 | 1.95 / 29.37 | element 10 |
| 18 | 51.2305 | 9.388 | air |  |
| 19 | 50.9241 | 2.999 | 1.83481 / 42.73 | element 11 |
| 20 | -182.3279 | 2.176 | air |  |
| 21 | -80.2256 | 1 | 1.883 / 40.66 | element 12 |
| 22 | -715.7217 | 7.722 | air |  |
| 23 | 101.2327 | 2.235 | 1.83481 / 42.73 | element 13 |
| 24 | -257.5032 | 2.215 | air | asphere |
| 25 | -283.1336 | 4.085 | 1.58144 / 40.98 | element 14, asphere |
| 26 | -18.4049 | 1 | 1.90366 / 31.27 | element 15 |
| 27 | 87.0702 | 3.11 | air |  |
| 28 | -136.5964 | 6.525 | 1.59319 / 67.9 | element 16 |
| 29 | -38.7359 | 23.354837 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.67289E-07 | -1.0326E-09 | 5.37315E-12 | -4.58982E-15 |
| 24 | 0 | 4.43454E-06 | 2.09008E-08 | -1.49527E-10 | 8.49155E-13 |
| 25 | 0 | -2.21915E-05 | 1.15956E-07 | -1.94063E-09 | 9.93961E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.7 | mm | 0.0988 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 23.35 | mm | 0.0934 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.97 deg | 19.9 | mm | 0.398 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
