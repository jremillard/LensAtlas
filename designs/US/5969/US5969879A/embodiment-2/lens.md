# Zoom lens, 10 elements, 9.99 to 30.01 mm, f/2.67 to 2.72

- lens: US5969879A/embodiment-2
- source: US5969879A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.99 to 30.01
- f_number: 2.67 to 2.72
- half_field_deg: 29.08 to 10.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact zoom lens system". It has
10 elements and one aspheric surface. The focal length is 9.99 to 30.01 mm at f/2.67 to 2.72, with a
half field of 29.08 to 10.49 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.99 | 2.67 | 29.08 | 4.056 | 15.578 | 8.082 | 5.644 | 5 |
| 2 | not given | not given | 15.53 | 12.052 | 7.581 | 6.377 | 7.326 | 5 |
| 3 | 30.01 | 2.72 | 10.49 | 15.924 | 3.71 | 6.534 | 7.137 | 5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.244 | 1 | 1.847 / 23.8 | element 1 |
| 2 | 28.436 | 5.03 | 1.774 / 49.6 | element 2 |
| 3 | 409.333 | 0.1 | air |  |
| 4 | 22.304 | 3.48 | 1.639 / 55.5 | element 3 |
| 5 | 52.809 | d5 | air |  |
| 6 | 57.073 | 0.8 | 1.806 / 33.3 | element 4 |
| 7 | 6.846 | 4.04 | air |  |
| 8 | -29.875 | 0.8 | 1.518 / 59 | element 5 |
| 9 | 8.127 | 2 | 1.847 / 23.8 | element 6 |
| 10 | 35.711 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 20.212 | 2.2 | 1.774 / 49.6 | element 7 |
| 13 | -12.433 | 0.3 | air |  |
| 14 | -10.753 | 0.8 | 1.728 / 28.3 | element 8 |
| 15 | -53.237 | d15 | air |  |
| 16 | 19.408 | 0.8 | 1.847 / 23.8 | element 9 |
| 17 | 10.033 | 2.12 | 1.589 / 61.3 | element 10 |
| 18 | -24.725 | d18 | air | asphere |
| 19 | infinity | 5 | 1.517 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | -7.514932 | 2.71327E-05 | -1.22756E-06 | 6.80569E-08 | -1.19203E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.99 | mm | 0.04 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 30.01 | mm | 0.15 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table 5 of the patent prints the first column of spaces as the telephoto position with a full
  field of 20.98 degrees. These spaces give the short focal length of 9.99 mm, so the names and
  fields of the outer columns are exchanged. The fields are entered with the focal lengths they
  belong to: both ends then have the same image height of 5.56 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
