# Camera lens, 9 elements, 18.4 mm, f/5.71

- lens: US12724252B2/example-2
- source: US12724252B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.4
- f_number: 5.71
- half_field_deg: 19.68
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and
method for manufacturing the zoom optical system". It has 9 elements and 6 aspheric surfaces. The
focal length is 18.4 mm at f/5.71, with a half field of 19.68 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.683 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -129.182 | 1 | 1.741 / 52.76 | element 1 |
| 2 | 9.532 | 0.05 | 1.56093 / 36.64 | element 2 |
| 3 | 6.858 | 2.538 | air | asphere |
| 4 | 13.334 | 2.3 | 1.90265 / 35.72 | element 3 |
| 5 | 47.321 | 8.735 | air |  |
| 6 | infinity | 1 | air |  |
| 7 | infinity | 0.7 | air | stop |
| 8 | 6.988 | 2.376 | 1.496997 / 81.61 | element 4 |
| 9 | -53.107 | 0.374 | air |  |
| 10 | 15.475 | 1.767 | 1.531131 / 55.75 | element 5, asphere |
| 11 | 16.211 | 0.69 | air | asphere |
| 12 | -29.593 | 2.194 | 1.496997 / 81.61 | element 6 |
| 13 | -6.685 | 0.9 | 1.882023 / 37.22 | element 7 |
| 14 | -20.145 | 7.509 | air | asphere |
| 15 | -10.562 | 1.2 | 1.882023 / 37.22 | element 8, asphere |
| 16 | -14.452 | 4.438 | air | asphere |
| 17 | 113.759 | 3.01 | 1.95375 / 32.33 | element 9 |
| 18 | -168.33 | 8.57485 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.519 | -1.0183E-04 | -1.2459E-06 | 3.6115E-09 | -1.9727E-10 |
| 10 | 0 | -3.4705E-04 | 1.3896E-06 | -2.7121E-08 | 2.489E-08 |
| 11 | 0 | -6.4815E-04 | -6.7139E-06 | 9.0303E-08 | 5.7656E-08 |
| 14 | 0 | 5.7814E-04 | 1.3551E-05 | 2.3393E-07 | -5.2514E-09 |
| 15 | -0.259 | 3.4284E-04 | -2.9692E-06 | 9.9964E-09 | -1.3394E-10 |
| 16 | 0.217 | 3.4208E-04 | -2.1674E-06 | 1.438E-09 | 2.002E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.4 | mm | 0.0736 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 8.579 | mm | 0.0343 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 19.683 deg | 19.683 | mm | 0.394 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 6.54312). The patent means something else, or the number was misread.
