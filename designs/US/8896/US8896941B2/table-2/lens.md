# Camera lens, 7 elements, 36 mm, f/1.85

- lens: US8896941B2/table-2
- source: US8896941B2
- example: Table 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 1.85
- half_field_deg: 22.79
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Image capturing lens, optical apparatus having
same, and method for manufacturing image-capturing lens". It has 7 elements and one aspheric
surface. The focal length is 36 mm at f/1.85, with a half field of 22.79 degrees.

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
- Half field: 22.79 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 424.2496 | 1.4 | 1.51633 / 64.15 | element 1 |
| 2 | 23.2189 | 5.29 | air |  |
| 3 | 26.1583 | 5.92 | 1.72916 / 54.68 | element 2 |
| 4 | -273.1932 | 0.1 | air |  |
| 5 | 14.9149 | 2.48 | 1.7725 / 49.6 | element 3 |
| 6 | 12.3301 | 7.58 | air |  |
| 7 | infinity | 10.4271 | air | stop |
| 8 | -15.0479 | 3 | 1.84666 / 23.78 | element 4 |
| 9 | -274.2622 | 0.24 | air |  |
| 10 | -155.0749 | 6 | 1.7725 / 49.6 | element 5 |
| 11 | -22.0079 | 0.1 | air |  |
| 12 | 164.5291 | 0.1 | 1.55389 / 38.09 | element 6, asphere |
| 13 | 164.5291 | 4.87 | 1.804 / 46.58 | element 7 |
| 14 | -31.2668 | 37 | air |  |
| 15 | infinity | 1.5 | 1.51633 / 64.15 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -7.087E-06 | 8.6197E-10 | 1.4544E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.79 deg | 14.1 | mm | 0.282 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
- **Doubtful value** `ih` (calculated 14.755): 2ω = 45.6 with f = 36 gives a calculated image height
  of 14.75, but Y = 14.10 is printed (same value as in all other examples).
