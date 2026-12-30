# Miniature camera lens, 6 elements, f/1.801

- lens: US11314060B2/embodiment-1
- source: US11314060B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.261
- f_number: 1.801
- half_field_deg: 38.775
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Wide angle lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.261 mm at f/1.801, with a half field of
38.775 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.52 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.775 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.594 | 0.736 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 5.827 | 0.101 | air | asphere |
| 3 | 8.447 | 0.219 | 1.6713 / 19.24 | element 2, asphere |
| 4 | 3.872 | 0.31 | air | asphere |
| 5 | 10.357 | 0.401 | 1.5439 / 55.95 | element 3, asphere |
| 6 | 15.959 | 0.182 | air | asphere |
| 7 | 48.142 | 0.288 | 1.6713 / 19.24 | element 4, asphere |
| 8 | 12.395 | 0.305 | air | asphere |
| 9 | 25.644 | 0.57 | 1.5439 / 55.95 | element 5, asphere |
| 10 | -1.826 | 0.527 | air | asphere |
| 11 | -3.034 | 0.368 | 1.5352 / 56.12 | element 6, asphere |
| 12 | 2.24 | 0.3 | air | asphere |
| 13 | infinity | 0.11 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.49 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.001423 | 3.841E-03 | -1.0465E-02 | 1.5938E-02 | 2.0409E-02 | -7.3628E-02 | 6.8456E-02 | -2.124E-02 |
| 2 | -0.44367 | -1.0986E-01 | 1.3785E-01 | -1.1615E-01 | 6.4739E-02 | -2.7724E-02 | 7.4845E-03 | -1.6282E-03 |
| 3 | -0.57909 | -2.1365E-01 | 3.4388E-01 | -1.4238E-01 | -4.606E-01 | 1.3201E+00 | -1.8001E+00 | 1.4122E+00 |
| 4 | 0.11124 | -1.4067E-01 | 2.5965E-01 | -1.0587E-01 | -5.9925E-02 | 7.9733E-02 | -1.3742E-02 | 8.3297E-03 |
| 5 | 0.94576 | -9.6787E-02 | -3.2332E-01 | 1.9186E+00 | -6.3961E+00 | 1.2989E+01 | -1.6744E+01 | 1.3322E+01 |
| 6 | 5.9903 | -1.7748E-01 | -2.8905E-04 | 4.5813E-01 | -1.4589E+00 | 2.1868E+00 | -2.0206E+00 | 1.207E+00 |
| 7 | -247.42 | -3.1796E-01 | 1.7328E-01 | 4.9938E-02 | -2.2366E-01 | 2.3113E-01 | -3.2521E-01 | 3.5184E-01 |
| 8 | 2.5261 | -2.7682E-01 | 7.9375E-02 | 1.5396E-01 | -2.4582E-01 | 1.6481E-01 | -6.7596E-02 | 2.1476E-02 |
| 9 | 4.8104 | -5.0446E-02 | -1.1556E-01 | 3.4127E-02 | 9.8794E-02 | -1.2638E-01 | 7.1652E-02 | -2.4513E-02 |
| 10 | -2.9832 | 4.4122E-02 | -1.1838E-01 | 6.5669E-02 | -1.7137E-02 | 9.8329E-03 | -5.9724E-03 | 1.7125E-03 |
| 11 | -3.0068 | -1.7462E-01 | 7.7134E-02 | -9.1244E-03 | -8.8196E-04 | 2.0451E-04 | 3.0225E-05 | -1.0756E-05 |
| 12 | -16.217 | -1.192E-01 | 6.5648E-02 | -2.5435E-02 | 6.523E-03 | -1.0913E-03 | 1.1214E-04 | -6.4193E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.49 | mm | 0.085 | printed | last thickness of the lens table in text.md |
| f | focal length |  | 4.261 | mm | 0.017 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Real rays near the edge of the pupil and off the axis do not meet. The patent prints the terms up
  to A16 only, while embodiments 2 to 4 have A18 and A20 too (-0.5987 and 0.105 for R3 of embodiment
  2). They seem to be left out in the print of this embodiment.
- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
- Focal length: 4.268 mm follows from the table.
