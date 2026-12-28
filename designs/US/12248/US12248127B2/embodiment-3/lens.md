# Zoom lens, 12 elements, 24.722 to 43.649 mm, f/2.91

- lens: US12248127B2/embodiment-3
- source: US12248127B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.722 to 43.649
- f_number: 2.91
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by TAMRON CO., LTD. from the patent "Zoom lens and image device". It has 12 elements and
5 aspheric surfaces. The focal length is 24.722 to 43.649 mm at f/2.91. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 | d18 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 24.722 | 2.91 | not given | 31.322 | 2.907 | 6.044 | 13 |
| 2 | 33.903 | 2.91 | not given | 13.54 | 2.64 | 6.312 | 19.158 |
| 3 | 43.649 | 2.91 | not given | 2.429 | 2.6 | 6.352 | 25.322 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.952 | 1.5 | 1.72916 / 54.67 | element 1 |
| 2 | 21.265 | 10.9 | air |  |
| 3 | 237.042 | 1.2 | 1.497 / 81.61 | element 2 |
| 4 | 37.966 | 6.4 | air |  |
| 5 | 47.328 | 3.1 | 1.8 / 29.84 | element 3 |
| 6 | 97.297 | d6 | air | asphere |
| 7 | infinity | 1 | air | stop |
| 8 | 47.289 | 4.4 | 1.61875 / 63.73 | element 4, asphere |
| 9 | -50.951 | 1.45 | air | asphere |
| 10 | -29.943 | 1 | 1.51823 / 58.9 | element 5 |
| 11 | -309.633 | 0.26 | air |  |
| 12 | 91.408 | 5.4 | 1.497 / 81.61 | element 6 |
| 13 | -29.493 | 0.2 | air |  |
| 14 | 131.839 | 1 | 1.65412 / 39.68 | element 7 |
| 15 | 19.682 | 8.4 | 1.497 / 81.61 | element 8 |
| 16 | -29.677 | d16 | air |  |
| 17 | 181.727 | 0.8 | 1.5168 / 64.2 | element 9 |
| 18 | 17.55 | d18 | air |  |
| 19 | 30.729 | 7.8 | 1.59282 / 68.62 | element 10 |
| 20 | -23.631 | 0.2 | air |  |
| 21 | -38.214 | 1 | 1.5168 / 64.2 | element 11 |
| 22 | 34.923 | 5.26 | air |  |
| 23 | -45.12 | 1.8 | 1.76802 / 49.24 | element 12, asphere |
| 24 | -339.37 | d24 | air | asphere |
| 25 | infinity | 2.5 | 1.5168 / 64.17 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -2.42337E-06 | -4.13743E-09 | -1.0093E-11 | 6.08312E-14 | -1.34618E-16 |
| 8 | 0 | -7.53617E-06 | 2.23917E-08 | 2.23406E-11 | 1.62568E-12 | -5.76875E-15 |
| 9 | 0 | 1.48132E-05 | 3.88226E-08 | 1.2126E-10 | 1.24904E-12 | -4.43535E-15 |
| 23 | 0 | -9.92712E-05 | 1.9662E-07 | 3.1224E-10 | -7.57955E-12 | 3.296E-14 |
| 24 | 0 | -7.60952E-05 | 3.13986E-07 | -6.31332E-10 | 4.37504E-14 | 4.95619E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.722 | mm | 0.0989 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 33.903 | mm | 0.136 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 43.649 | mm | 0.175 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 21.633 mm at position 1: no field angle is given for it.
- Image height 21.633 mm at position 2: no field angle is given for it.
- Image height 21.633 mm at position 3: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
- Surface 6 A6 is misprinted as -4.1374.3E-09 and is read as -4.13743E-09.
