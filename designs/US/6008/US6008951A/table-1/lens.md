# Projector zoom lens for a tilting-mirror chip, 21 to 30 mm, F/3, 11 elements

- lens: US6008951A/table-1
- source: US6008951A
- example: TABLE 1 (FIG. 3 and 4)
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- f_number: 3.0
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a projector with a chip of tiny tilting mirrors. The last three elements stay in
place and are thin, so that the lamp light can reach the chip beside them. Two groups in front of
them move. The picture field is larger than the chip, so the lens can be shifted to throw the
picture upward. By Texas Instruments.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number. The patent prints only
  glass names. The values are those of the Schott catalog, acrylic 1.4918 and Corning 7056 1.487.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 17.
- F-number 3 (about, in both positions).
- Half field: see the table. The text prints the full angles 33.1 and 23.4 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d7 | d14 | half field (deg) |
|---|---|---|---|---|
| 1 | 2009 | 42.0116 | 10.033 | 16.55 |
| 2 | 1989 | 15.0114 | 33.5026 | 11.7 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 516.185912 | 2.9972 | 1.5168 / 64.2 | BK7 |
| 2 | 40.333422 | 8.89 | air |  |
| 3 | 70.512178 | 5.0038 | 1.4918 / 57.4 | acrylic |
| 4 | 41.778428 | 10.6934 | air | asphere |
| 5 | 2622.288126 | 2.9972 | 1.56883 / 56 | BAK4 |
| 6 | 36.933124 | 9.4488 | 1.7552 / 27.6 | SF4 |
| 7 | 60.684918 | d7 | air |  |
| 8 | 102.147624 | 10.1854 | 1.4918 / 57.4 | acrylic, asphere |
| 9 | -90.149172 | 35.8648 | air |  |
| 10 | -142.05331 | 3.9878 | 1.7552 / 27.6 | SF4 |
| 11 | 97.80905 | 13.589 | 1.5168 / 64.2 | BK7 |
| 12 | -65.181226 | 2.3368 | air |  |
| 13 | 86.388448 | 10.8966 | 1.62041 / 60.3 | SK16 |
| 14 | -122.901456 | d14 | air |  |
| 15 | 21.740622 | 5.0038 | 1.7552 / 27.6 | SF4 |
| 16 | 18.036032 | 4.0132 | air |  |
| 17 | infinity | 2.0066 | air | aperture stop |
| 18 | 328.254106 | 7.0104 | 1.56883 / 56 | BAK4 |
| 19 | -21.408644 | 2.9972 | 1.7552 / 27.6 | SF4 |
| 20 | -46.084236 | 30.988 | air |  |
| 21 | infinity | 2.9972 | 1.487 | window, Corning 7056 |
| 22 | infinity | 0.9906 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.639507 | -3.53761E-06 | -7.96997E-10 | -4.74801E-14 | 5.54876E-17 |
| 8 | 0 | -2.64781E-06 | -2.77483E-10 | -1.85822E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.574 | mm | 0.15 | printed | text (21) |
| f_2 | focal length | position 2 | 30.226 | mm | 0.15 | printed | text (21) |
| length_1 | first to last vertex of the lens | position 1 | 189.967 | mm | 0.02 | printed | text (22) |
| length_2 | first to last vertex of the lens | position 2 | 186.436 | mm | 0.02 | printed | text (22) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen.
- The patent is in inches. All lengths are multiplied by 25.4.
- The text prints the two lengths of the lens the other way round: 7.34 inches for the short focal
  length and 7.479 for the long one. The table gives 7.479 and 7.340.
- The table prints the largest and smallest spaces only. The largest first space goes with the
  smallest second one: only so do both focal lengths and the place of the chip agree.
- The distances of the screen are calculated from the printed magnifications of 100 and 67. With
  them the picture lies within 0.05 mm of the printed place of the chip.
- The table was read by an AI from the text of the patent and traced before it was taken.
