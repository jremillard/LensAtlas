# Camera lens, 11 elements, 85 mm, f/1.24

- lens: US10281735B2/embodiment-4
- source: US10281735B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- f_number: 1.24
- half_field_deg: 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
incorporating the same". It has 11 elements and 2 aspheric surfaces. The focal length is 85 mm at
f/1.24, with a half field of 14.3 degrees.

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
- Half field: 14.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.51633 / 64.1 |  |
| 2 | infinity | 2 | air |  |
| 3 | 121.371 | 3.33 | 1.84666 / 23.9 | element 1 |
| 4 | 222.042 | 0.22 | air |  |
| 5 | 69.664 | 9.9 | 1.497 / 81.5 | element 2, asphere |
| 6 | -77761.066 | 0.15 | air |  |
| 7 | 40.105 | 12.21 | 1.59522 / 67.7 | element 3 |
| 8 | 159.244 | 2.89 | 1.72047 / 34.7 | element 4 |
| 9 | 30.35 | 6.08 | air |  |
| 10 | 67.763 | 6.76 | 1.7725 / 49.6 | element 5 |
| 11 | -692.244 | 3.65 | 1.72047 / 34.7 | element 6 |
| 12 | 33.652 | 8.02 | air |  |
| 13 | infinity | 7.85 | air | stop |
| 14 | -35.775 | 1.95 | 1.6727 / 32.1 | element 7 |
| 15 | 63.478 | 10.17 | 1.881 / 40.1 | element 8 |
| 16 | -50.818 | 0.15 | air |  |
| 17 | 247.394 | 4.15 | 1.854 / 40.4 | element 9 |
| 18 | -137.022 | 0.8 | air | asphere |
| 19 | 257.38 | 2.03 | 1.71736 / 29.5 | element 10 |
| 20 | 74.361 | 3.5 | 1.881 / 40.1 | element 11 |
| 21 | 602.285 | 39.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -0.646456 | -1.63519E-07 | -2.76686E-11 | -4.93289E-14 | 1.00681E-17 |
| 18 | 7.88575 | 3.04672E-07 | 3.32275E-10 | -1.04662E-12 | 1.27587E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 39.7 | mm | 0.159 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.3 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
