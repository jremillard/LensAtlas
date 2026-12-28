# Wide-angle lens, 6 elements, 1.691 mm, f/2.31

- lens: US8416510B2/table-5
- source: US8416510B2
- example: Table 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.691
- f_number: 2.31
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Optical Logic Inc. from the patent "Imaging lens". It has 6 elements and 2
aspheric surfaces. The focal length is 1.691 mm at f/2.31, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.4 | 0.9 | 1.58913 / 61.2 | element 1 |
| 2 | 3.5 | 2 | air |  |
| 3 | 145.694 | 0.7 | 1.58913 / 61.2 | element 2 |
| 4 | 2.226 | 1.71 | air |  |
| 5 | -4.641 | 1.4 | 1.6142 / 26 | element 3, asphere |
| 6 | -2.889 | 1.15 | air | asphere |
| 7 | infinity | 0.05 | air | stop |
| 8 | -7.445 | 1.3 | 1.497 / 81.6 | element 4 |
| 9 | -2.559 | 0.1 | air |  |
| 10 | 9.565 | 2 | 1.6968 / 55.5 | element 5 |
| 11 | -2.116 | 0.6 | 1.80518 / 25.5 | element 6 |
| 12 | -7.339 | 0.7 | air |  |
| 13 | infinity | 0.7 | 1.51633 / 64.1 |  |
| 14 | infinity | 2.6282 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 3.219877 | -1.139024E-02 | -7.093122E-04 | 1.037022E-03 | 1.171623E-04 |
| 6 | -3.522369 | -9.112171E-03 | 4.321147E-04 | 7.222161E-04 | 6.192127E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.691 | mm | 0.00676 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- The aspheric formula is not legible in the text. The conic constants of this example are taken as
  printed k minus 1, which gives the sharper image; examples 1 to 4 of the same patent use the
  printed k directly, so this reading is uncertain.
