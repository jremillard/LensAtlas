# Zoom lens, 11 elements, 12 to 72 mm, f/1.2 to 1.4

- lens: US4818083A/claim-15
- source: US4818083A
- example: Claim 15, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12 to 72
- f_number: 1.2 to 1.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 11
elements with spherical surfaces only. The focal length is 12 to 72 mm at f/1.2 to 1.4. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12 | 1.2 | not given | 1 | 40.808 | 22.376 | 4.181 | 6.332610 |
| 2 | 29 | not given | not given | 23.87 | 17.938 | 20.186 | 6.371 | 6.332414 |
| 3 | 72 | 1.4 | not given | 40.808 | 1 | 23.556 | 3 | 6.332521 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164.7468 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 65.8749 | 9.9 | 1.60311 / 60.7 | element 2 |
| 3 | -184.0637 | 0.15 | air |  |
| 4 | 48.6323 | 5.2 | 1.6968 / 55.52 | element 3 |
| 5 | 101.2168 | d5 | air |  |
| 6 | 57.6084 | 1 | 1.7725 / 49.66 | element 4 |
| 7 | 18.9625 | 7.3 | air |  |
| 8 | -24.963 | 1 | 1.6779 / 55.33 | element 5 |
| 9 | 28.185 | 4 | 1.84666 / 23.78 | element 6 |
| 10 | -260.2746 | d10 | air |  |
| 11 | 1399.3348 | 4.2 | 1.7725 / 49.66 | element 7 |
| 12 | -29.801 | 1.1 | air |  |
| 13 | -22.4006 | 1.2 | 1.84666 / 23.78 | element 8 |
| 14 | -39.0155 | 1.5 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 355.6424 | 3.8 | 1.7725 / 49.66 | element 9 |
| 17 | -43.8189 | 0.15 | air |  |
| 18 | 41.1951 | 6.8 | 1.6968 / 55.52 | element 10 |
| 19 | -29.4069 | 1.2 | 1.84666 / 23.78 | element 11 |
| 20 | -238.5031 | d20 | air |  |
| 21 | infinity | 14 | 1.51633 / 64.15 |  |
| 22 | infinity | 1 | air |  |
| 23 | infinity | 6 | 1.51633 / 64.15 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.5 | printed | lens table of Claim 15 in text.md |
| f_2 | focal length | position 2 | 29 | mm | 0.6 | printed | lens table of Claim 15 in text.md |
| f_3 | focal length | position 3 | 72 | mm | 2.9 | printed | lens table of Claim 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 12.36, 29.40 and 69.80 where the patent prints 12, 29 and 72. The
  image stays in place in all three positions (within 0.003 mm) with the numbers as printed, and all
  embodiments of the patent differ in the same way, so the printed focal lengths are nominal values
  and not a sign of a misprint. The tolerance is wide for this reason.
- Misprint: this claim prints the index 1.85666 for surface 13. The table of embodiment 12, which is
  the same lens, prints 1.84666, the glass of the other embodiments. With it the three focal lengths
  are 12.36, 29.40 and 69.80, as for all other embodiments, and the image moves by less than 0.001 mm.
  Embodiment 12 prints the Abbe number 64.15 for surface 2 where this claim has 60.70; 60.70 belongs
  to the index 1.60311.
