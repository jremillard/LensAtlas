# Miniature camera lens, 5 elements, 5.06 mm, f/2.8

- lens: US8547649B2/embodiment-4
- source: US8547649B2
- example: Embodiment 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.06
- f_number: 2.8
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Newmax Technology Co., Ltd. from the patent "Five-piece optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 5.06 mm at f/2.8, with a
half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2.83374 | 0.516371 | 1.535 / 56 | element 1, asphere |
| 3 | -33.5741 | 0.390597 | air | asphere |
| 4 | 191.8077 | 0.334781 | 1.607 / 27 | element 2, asphere |
| 5 | 3.482144 | 0.11527 | air | asphere |
| 6 | 5.366991 | 0.742505 | 1.535 / 57 | element 3, asphere |
| 7 | -12.1643 | 0.66271 | air | asphere |
| 8 | -1.90714 | 0.656841 | 1.531 / 56 | element 4, asphere |
| 9 | -1.40164 | 0.315902 | air | asphere |
| 10 | 4.063234 | 1.041432 | 1.531 / 56 | element 5, asphere |
| 11 | 1.563888 | 0.645652 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.167336 |  |
| 13 | infinity | 0.566297 | air |  |
| 14 | infinity | 0.318664 | 1.5168 / 64.167336 |  |
| 15 | infinity | 0.041506 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.21071 | -8.5E-04 | -3.68E-03 | -6.7E-04 | -2.38E-03 |
| 3 | 753.2901 | -6.58E-03 | -4.1E-04 | -2.85E-03 | -1.1E-03 |
| 4 | -1037.23 | -1.001E-02 | 1.48E-04 | 1.259E-03 | -3.56E-05 |
| 5 | -0.15723 | -1.2E-04 | -4.5E-04 | 2.14E-04 | 1.6E-04 |
| 6 | 6.331358 | 3.7E-07 | -4.52E-08 | 5.77E-07 | 5.18E-07 |
| 7 | 37.21635 | -3.22E-09 | 3.33E-06 | 7.27E-07 | 3.23E-08 |
| 8 | -0.63993 | 1.2823E-02 | 1.158E-03 | 5.54E-04 | -2E-04 |
| 9 | -0.87743 | 1.8622E-02 | 4.339E-03 | 2.01E-04 | 1.13E-04 |
| 10 | -33.4635 | -2.305E-02 | 9.74E-04 | 2.94E-04 | -8.2E-05 |
| 11 | -5.51178 | -1.904E-02 | 2.127E-03 | -2E-04 | 4E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.06 | mm | 0.0202 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
