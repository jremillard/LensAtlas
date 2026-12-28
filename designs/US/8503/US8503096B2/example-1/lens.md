# Camera lens, 7 elements, 25.669 mm, f/1.44

- lens: US8503096B2/example-1
- source: US8503096B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.669
- f_number: 1.44
- half_field_deg: 22.93
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Inner focus lens, interchangeable lens
apparatus and camera system". It has 7 elements and 3 aspheric surfaces. The focal length is 25.669
mm at f/1.44, with a half field of 22.93 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.9335 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.7454 | 4.2023 | 1.883 / 40.8 | element 1 |
| 2 | 68.346 | 0.5883 | air |  |
| 3 | 39.4209 | 1.2 | 1.51198 / 54.6 | element 2 |
| 4 | 10.0271 | 5.9782 | air |  |
| 5 | infinity | 5.64 | air | stop |
| 6 | -11.0338 | 1 | 1.80518 / 25.5 | element 3 |
| 7 | 34.6783 | 6.5496 | 1.883 / 40.8 | element 4 |
| 8 | -17.8413 | 0.1 | air |  |
| 9 | 37.3883 | 4.2055 | 1.80139 / 45.4 | element 5 |
| 10 | -32.9163 | 1.91 | air | asphere |
| 11 | -126.8308 | 1 | 1.68893 / 31.2 | element 6, asphere |
| 12 | 27.174 | 6.2273 | air | asphere |
| 13 | 114.1915 | 3.9262 | 1.8348 / 42.7 | element 7 |
| 14 | -33.7912 | 18.033163 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | 2.11487E-05 | -4.74672E-08 | 2.19448E-10 | -5.03837E-13 | 0 |
| 11 | 0 | 3.62979E-05 | -4.48579E-07 | 2.76766E-09 | -7.32635E-12 | 2.28019E-15 |
| 12 | 0 | 4.2924E-05 | -4.05961E-07 | 2.90164E-09 | -1.27839E-11 | 3.16035E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.6692 | mm | 0.103 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 18.03332 | mm | 0.0721 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.9335 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
