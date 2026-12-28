# Camera lens, 10 elements, 51.5 mm, f/1.85

- lens: US12455430B2/example-22
- source: US12455430B2
- example: Example 22, TABLE-US-00022 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.5
- f_number: 1.85
- half_field_deg: 22.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method of
manufacturing optical system". It has 10 elements and 3 aspheric surfaces. The focal length is 51.5
mm at f/1.85, with a half field of 22.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -47.35217 | 2.5 | 1.6727 / 32.2 | element 1 |
| 2 | 94.4797 | 3.5 | 1.94595 / 18 | element 2 |
| 3 | 340.13397 | 3.236 | air |  |
| 4 | -287.21979 | 5 | 1.72916 / 54.6 | element 3 |
| 5 | -56.3493 | 0.1 | air |  |
| 6 | 35.86692 | 6 | 1.804 / 46.6 | element 4, asphere |
| 7 | -2318.4351 | 0.2 | air |  |
| 8 | 45.6733 | 7 | 1.59319 / 67.9 | element 5 |
| 9 | -80.81919 | 1.5 | 1.64769 / 33.7 | element 6 |
| 10 | 23.62983 | 4.933 | air |  |
| 11 | infinity | 12.719 | air | stop |
| 12 | infinity | 3 | air |  |
| 13 | -19.53832 | 1.1 | 1.7552 / 27.6 | element 7 |
| 14 | -43.1821 | 1.5 | air |  |
| 15 | 190.26772 | 7 | 1.75501 / 51.2 | element 8, asphere |
| 16 | -24.77289 | 2.111 | air | asphere |
| 17 | -104.87147 | 2.5 | 1.94595 / 18 | element 9 |
| 18 | -78.84438 | 14.09 | air |  |
| 19 | -38.56539 | 1.9 | 1.64769 / 33.7 | element 10 |
| 20 | -200.67448 | 7 | air |  |
| 21 | infinity | 1.6 | 1.5168 / 64.1 |  |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.58615E-06 | -8.54477E-10 | -4.09102E-13 | 5.85218E-16 |
| 15 | 0 | 4.66858E-07 | -2.10629E-08 | 1.67228E-10 | -2.90665E-13 |
| 16 | 0 | 8.47233E-06 | 2.18602E-10 | 2.67616E-11 | 1.23427E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.5 | mm | 0.206 | printed | TABLE-US-00022 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 9.6 | mm | 0.051 | printed | TABLE-US-00022 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.9 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
