# Camera lens, 9 elements, 10.15 mm, f/2.9

- lens: US12416787B2/table-29
- source: US12416787B2
- example: Table 28, TABLE-US-00029 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.15
- f_number: 2.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 9 elements and 12 aspheric surfaces. The focal length is 10.15 mm at f/2.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- F-number 2.9 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 7.2 | 1.717 / 29.5 | element 1, prism, unfolded |
| 2 | infinity | 2.5 | air |  |
| 3 | -23.862 | 0.62 | 1.544 / 56 | element 2, asphere |
| 4 | 10.398 | 0.22 | air | asphere |
| 5 | 8.329 | 0.806 | 1.846 / 23.7 | element 3 |
| 6 | 10.854 | 7.538 | air |  |
| 7 | 4.88593 | 1.48 | 1.497 / 81.5 | element 4, asphere |
| 8 | -235.19999 | 0.1 | air | asphere |
| 9 | 11.80583 | 0.876 | 1.544 / 56 | element 5, asphere |
| 10 | 78.42016 | 1 | air | asphere |
| 11 | -9.97067 | 0.58 | 1.846 / 23.7 | element 6 |
| 12 | 112.52125 | 0.22 | air |  |
| 13 | 26.14151 | 1 | 1.535 / 56 | element 7, asphere |
| 14 | -8.30748 | 3.6 | air | asphere |
| 15 | -6.14597 | 1.051 | 1.66 / 20.4 | element 8, asphere |
| 16 | -4.307 | 0.48 | air | asphere |
| 17 | -7.16836 | 0.58 | 1.535 / 56 | element 9, asphere |
| 18 | 9.06035 | 3.033 | air | asphere |
| 19 | infinity | 0.21 | 1.516 / 64.1 | filter or cover glass |
| 20 | infinity | 0.357 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 26.999618 | -2.412E-04 | 4.838E-05 | -7.961E-07 | 0 | 0 | 0 |
| 4 | -1.887399 | -1.927E-04 | 4.702E-05 | -1.24E-06 | 0 | 0 | 0 |
| 7 | -0.17031 | -1.399E-04 | -2.557E-05 | -8.14E-06 | 1.767E-07 | -5.874E-08 | 0 |
| 8 | -99 | 1.876E-04 | 6.943E-06 | 2.67E-06 | -7.669E-07 | 3.859E-08 | 0 |
| 9 | 0 | -5.869E-04 | 2.211E-05 | 1.031E-05 | 0 | 0 | 0 |
| 10 | -99 | -9.592E-04 | -1.421E-04 | 0 | 0 | 0 | 0 |
| 13 | 40.558455 | 1.223E-03 | -2.212E-04 | -3.845E-07 | 0 | 0 | 0 |
| 14 | -7.682722 | 2.432E-03 | 1.503E-06 | 1.328E-05 | 0 | 0 | 0 |
| 15 | -14.45329 | 4.962E-03 | -3.213E-04 | 6.607E-05 | -6.665E-07 | 0 | 0 |
| 16 | -11.43108 | -6.733E-04 | 1.026E-04 | -1.155E-04 | 3.503E-05 | 0 | 0 |
| 17 | -26.48213 | -2.899E-02 | 2.019E-03 | -2.097E-04 | 1.174E-04 | -9.543E-06 | 0 |
| 18 | -99 | -1.379E-02 | -6.785E-04 | 1.171E-03 | -3.024E-04 | 4.149E-05 | -2.361E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.15 | mm | 0.0406 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The first element is a prism that folds the light path. The patent prints the distances behind the
  folding face as -3.6 and -2.5. Here the path is unfolded: the prism is 7.2 thick and the space
  behind it is 2.5. The surfaces after the prism have numbers one lower than in the patent.
- The text only says that the stop is between the second and the third lens. Surface 7 is our
  choice.
- The table is the first of two zoom positions. In the second the spaces 7.538, 3.6 and 3.033 become
  0.85, 2 and 11.322.
