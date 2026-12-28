# Camera lens, 7 elements, 25.71 mm, f/1.74

- lens: US9841586B2/example-3
- source: US9841586B2
- example: Numerical Example 3, TABLE-US-00015 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.71
- f_number: 1.74
- half_field_deg: 22.81
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Single focal
length lens system, interchangeable lens apparatus, and camera system". It has 7 elements and 4
aspheric surfaces. The focal length is 25.71 mm at f/1.74, with a half field of 22.81 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.8143 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.3474 | 4.8241 | 1.90366 / 31.3 | element 1 |
| 2 | 95.3193 | 3.5 | air |  |
| 3 | 51.307 | 1.2 | 1.48749 / 70.4 | element 2 |
| 4 | 9.2256 | 13.5 | air |  |
| 5 | -19.4346 | 1 | 1.6355 / 23.9 | element 3, asphere |
| 6 | 51.7527 | 1.1622 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 86.2971 | 4.8292 | 1.72916 / 54.7 | element 4 |
| 9 | -15.8366 | 0.2 | air |  |
| 10 | 32.5486 | 7.0547 | 1.5338 / 55.6 | element 5, asphere |
| 11 | -21.7061 | 1.9 | air |  |
| 12 | -90.7955 | 1.4 | 1.6355 / 23.9 | element 6, asphere |
| 13 | 14.573 | 7.2076 | air | asphere |
| 14 | 42.2409 | 5.7677 | 1.92119 / 24 | element 7 |
| 15 | -49.7139 | 14.2545 | air |  |
| 16 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.999831 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -7.669E-05 | 0 | 0 | 0 |
| 10 | 0 | -1.28009E-05 | -8.00822E-08 | 0 | 0 |
| 12 | 0 | -6.90258E-06 | -7.04833E-08 | 3.07942E-10 | -4.21582E-13 |
| 13 | 0 | -3.69945E-05 | -1.61692E-07 | -3.62657E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.7099 | mm | 0.103 | printed | TABLE-US-00015 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.99974 | mm | 0.0129 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.8143 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
