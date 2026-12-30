# Phone camera lens, 6 elements, 4.7 mm

- lens: US10816771B2/table-1
- source: US10816771B2
- example: Tables 1 and 2 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: 1.45
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens with six lenses by AAC, the first of glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.762 behind surface 1, as printed in the patent.
- F-number 1.45 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.985 | 0.859 | 1.6031 / 60.60 | asphere |
| 2 | 4.614 | 0.172 | air | asphere |
| 3 | 5.553 | 0.203 | 1.6614 / 20.41 | asphere |
| 4 | 3.59 | 0.516 | air | asphere |
| 5 | 12.373 | 0.378 | 1.5439 / 55.95 | asphere |
| 6 | 12.367 | 0.309 | air | asphere |
| 7 | 2.388 | 0.251 | 1.6355 / 23.97 | asphere |
| 8 | 2.412 | 0.445 | air | asphere |
| 9 | 11.843 | 0.646 | 1.5439 / 55.95 | asphere |
| 10 | -2.415 | 0.716 | air | asphere |
| 11 | -1.977 | 0.242 | 1.5352 / 56.12 | asphere |
| 12 | 8.819 | 0.4 | air | asphere |
| 13 | infinity | 0.21 | air | filter or cover glass |
| 14 | infinity | 0.253 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.28745 | -1.2861E-03 | 2.2387E-02 | -3.3475E-02 | 3.1551E-02 | -1.7197E-02 | 5.1286E-03 | -6.5649E-04 |
| 2 | 5.748 | -4.4454E-02 | 7.9181E-03 | -4.0716E-03 | 7.1373E-03 | -5.8236E-03 | 1.9332E-03 | -2.528E-04 |
| 3 | 11.841 | -1.0125E-01 | 2.4679E-02 | 7.0456E-02 | -7.8757E-02 | 3.6665E-02 | -8.2136E-03 | 7.3748E-04 |
| 4 | 6.5788 | -6.6731E-02 | 1.1473E-02 | 8.3763E-02 | -6.202E-02 | -7.6845E-03 | 2.266E-02 | -6.3761E-03 |
| 5 | 70.11 | -4.1108E-02 | -8.9932E-02 | 2.6236E-01 | -4.085E-01 | 3.3652E-01 | -1.439E-01 | 2.4654E-02 |
| 6 | -216.77 | -8.9213E-02 | 7.1665E-02 | -6.2889E-02 | 1.8726E-02 | 3.1288E-03 | -3.8469E-03 | 6.7061E-04 |
| 7 | -8.8234 | -1.0393E-01 | 8.6356E-02 | -6.2239E-02 | 3.0391E-02 | -9.6741E-03 | 1.6477E-03 | -1.0964E-04 |
| 8 | -9.0439 | -8.9824E-02 | 5.5535E-02 | -2.9965E-02 | 1.0525E-02 | -2.4968E-03 | 3.4782E-04 | -2.0332E-05 |
| 9 | 6.3295 | -2.5017E-02 | -8.713E-03 | 1.0908E-02 | -6.0476E-03 | 1.5311E-03 | -1.7535E-04 | 7.4484E-06 |
| 10 | -4.1141 | -7.3459E-03 | -6.6357E-03 | 5.5416E-03 | -1.4238E-03 | 1.8203E-04 | -1.1991E-05 | 3.2593E-07 |
| 11 | -2.8583 | -3.8377E-02 | 3.6326E-03 | 2.9664E-03 | -8.1784E-04 | 9.0089E-05 | -4.7027E-06 | 9.5805E-08 |
| 12 | -103.92 | -2.5321E-02 | 3.3688E-03 | -1.0717E-04 | -6.7343E-05 | 8.9339E-06 | -3.9423E-07 | 5.7703E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.0188 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives the F-number as 1.45 or smaller.
- The table was read by an AI from the text of the patent and traced before it was taken.
