# Zoom lens, 6 elements, 4.07 to 14.25 mm, f/2.96 to 6.17

- lens: US8081253B2/example-3
- source: US8081253B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.07 to 14.25
- f_number: 2.96 to 6.17
- half_field_deg: 43.91 to 13.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 6 elements and 6 aspheric surfaces. The focal length is 4.07 to 14.25 mm at
f/2.96 to 6.17, with a half field of 43.91 to 13.89 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.07 | 2.96 | 43.91 | 11.65 | 2.3 | 2.74 |
| 2 | 6.43 | 3.68 | 29.155 | 6.36 | 4.83 | 2.85 |
| 3 | 14.25 | 6.17 | 13.895 | 1.6 | 13.74 | 2.49 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -57.999 | 0.8 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.2 | 2.5 | air | asphere |
| 3 | 11.815 | 1.19 | 2.10225 / 16.8 | element 2, asphere |
| 4 | 18.266 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 4.296 | 2.27 | 1.54969 / 71.75 | element 3, asphere |
| 7 | -9.05 | 0.1 | air | asphere |
| 8 | 5.495 | 1.35 | 1.92286 / 20.88 | element 4 |
| 9 | 2.856 | d9 | air |  |
| 10 | -10 | 0.8 | 1.52542 / 55.78 | element 5 |
| 11 | -11.124 | 0.16 | air |  |
| 12 | -15 | 1.68 | 1.58313 / 59.38 | element 6 |
| 13 | -5.592 | d13 | air | asphere |
| 14 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.4862E-03 | -3.26084E-05 | -1.55682E-07 | 7.46342E-09 | 0 | 0 |
| 2 | 0.392 | 1.5571E-03 | 1.17426E-05 | -2.92295E-07 | -1.27276E-07 | 0 | 0 |
| 3 | 0 | 2.81277E-04 | 2.02191E-07 | 0 | 2.1004E-08 | 2.0141E-09 | -1.39554E-10 |
| 6 | -2.195 | 1.00603E-03 | -1.08685E-04 | 1.06757E-06 | -1.49012E-06 | 0 | 0 |
| 7 | 0 | 1.64463E-04 | -4.05406E-05 | -1.34042E-05 | 0 | 0 | 0 |
| 13 | -1.481 | 1.97334E-04 | -1.36749E-05 | 1.20016E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.07 | mm | 0.0163 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.91 deg, position 1 | 3.85 | mm | 0.077 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 6.43 | mm | 0.0257 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 14.25 | mm | 0.057 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- **Doubtful value** `ih_1` (calculated 3.60212): with A14 the real trace gives 3.60 at all three
  positions, against the printed IH 3.85.
