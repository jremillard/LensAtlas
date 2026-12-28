# Camera lens, 10 elements, 30 mm, f/3.6

- lens: US9804372B2/example-3
- source: US9804372B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30
- f_number: 3.6
- half_field_deg: 24.48
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and imaging apparatus
including the same". It has 10 elements and 3 aspheric surfaces. The focal length is 30 mm at f/3.6,
with a half field of 24.48 degrees.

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
- Half field: 24.48 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.812 | 0.7 | 1.58313 / 59.4 | element 1 |
| 2 | 7.969 | 3.68 | air | asphere |
| 3 | -190.474 | 1.27 | 1.85478 / 24.8 | element 2 |
| 4 | -28.319 | 3.09 | air |  |
| 5 | -21.18 | 0.6 | 1.6968 / 55.5 | element 3 |
| 6 | -36.459 | 5.65 | air |  |
| 7 | infinity | 3.35 | air | stop |
| 8 | 22.38 | 3.84 | 1.497 / 81.5 | element 4 |
| 9 | -22.323 | 1.45 | air |  |
| 10 | -71.851 | 0.6 | 1.85478 / 24.8 | element 5 |
| 11 | 34.467 | 1.94 | 1.497 / 81.5 | element 6 |
| 12 | -438.352 | 0.15 | air |  |
| 13 | 33.224 | 3.33 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -17.325 | 0.5 | air | asphere |
| 15 | 77.106 | 1.51 | 1.80809 / 22.8 | element 8 |
| 16 | -82.773 | 1 | 1.7725 / 49.6 | element 9 |
| 17 | 16.455 | 26.35 | air |  |
| 18 | -31.477 | 2 | 1.48749 / 70.2 | element 10 |
| 19 | -30.109 | 13.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.375093 | -3.42161E-06 | 7.08749E-07 | -4.04432E-08 | 5.14453E-10 |
| 13 | 5.60586 | -5.62247E-05 | -1.37042E-07 | 8.66582E-09 | -7.10069E-11 |
| 14 | 0.133673 | 6.81269E-05 | -2.54151E-08 | 9.16855E-09 | -6.75387E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30 | mm | 0.12 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.99 | mm | 0.056 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.48 deg | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, aspheric terms.
