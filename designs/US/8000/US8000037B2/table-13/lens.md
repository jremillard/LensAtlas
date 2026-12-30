# Miniature camera lens, 4 elements, 2.77 mm

- lens: US8000037B2/table-13
- source: US8000037B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.77
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device,
and mobile terminal". It has 4 elements and 6 aspheric surfaces. The focal length is 2.77 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 0.67.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.973 | 0.684 | 1.507 / 54 | element 1, asphere |
| 2 | 6.025 | 0.441 | air | asphere |
| 3 | -6.278 | 1.255 | 1.574 / 29 | element 2, asphere |
| 4 | -55.007 | 0.236 | air | asphere |
| 5 | -1.865 | 0.05 | 1.574 / 29 | element 3, asphere |
| 6 | infinity | 0.325 | 1.487 / 70.440 | filter or cover glass |
| 7 | infinity | 0.13 | 1.574 / 29 | element 4 |
| 8 | 3.668 | 0.06 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.2686 | -3.992E-02 | -4.442E-01 | 1.859E+00 | -2.973E+00 | -1.104E+01 | 3.252E+01 | -2.351E+01 | 2.824E+01 | 1.833E+01 |
| 2 | -63.99 | -2.288E-02 | -4.353E-01 | 2.971E+00 | -1.262E+01 | -1.071E+00 | 5.235E+01 | 1.976E+01 | -4.102E+01 | -3.701E+02 |
| 3 | -358.4 | -5.755E-01 | 7.009E-01 | -5.609E+00 | 3.091E+00 | 1.45E+01 | 6.222E+00 | -1.137E+02 | -9.163E+01 | -2.801E+02 |
| 4 | -1000 | 9.811E-02 | -1.086E-01 | 4.361E-02 | 3.162E-03 | -7.185E-03 | -1.28E-03 | 9.964E-04 | 1.789E-04 | -6.126E-05 |
| 5 | -1.864 | 1.615E-01 | -2.703E-02 | -2.786E-03 | 9.852E-05 | 5.477E-04 | -7.008E-05 | 0 | 0 | 0 |
| 8 | -1e+09 | 2.583E-01 | -3.376E-01 | 1.484E-01 | -1.819E-02 | -4.895E-03 | 6.521E-04 | 3.346E-04 | 4.016E-05 | -2.832E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.77 | mm | 0.0111 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
