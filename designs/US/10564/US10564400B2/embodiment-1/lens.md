# Miniature camera lens, 6 elements, 4.144 mm, f/2

- lens: US10564400B2/embodiment-1
- source: US10564400B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.144
- f_number: 2
- half_field_deg: 40.28
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.144 mm at f/2, with a half field of 40.28
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.293 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.829 | 0.313 | 1.707 / 56.3 | element 1, asphere |
| 2 | 2.2 | 0.248 | air | asphere |
| 3 | 2.842 | 0.405 | 1.7048 / 56.8 | element 2, asphere |
| 4 | 5.048 | 0.317 | air | asphere |
| 5 | 15.614 | 0.307 | 1.6112 / 21 | element 3, asphere |
| 6 | 15.498 | 0.199 | air | asphere |
| 7 | -2.867 | 0.551 | 1.53 / 70 | element 4, asphere |
| 8 | -1.473 | 0.048 | air | asphere |
| 9 | -1.797 | 0.249 | 1.614 / 25.6 | element 5, asphere |
| 10 | -8.03 | 0.211 | air | asphere |
| 11 | 1.373 | 0.904 | 1.5241 / 43.32 | element 6, asphere |
| 12 | 1.606 | 0.743 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.721 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7137E-01 | -0.017181619 | 0.007733177 | -0.011400455 | 0.01334309 | -0.009900682 | 0.003134459 | -0.000355912 |
| 2 | 5.2515E-01 | -0.026105622 | -0.002318567 | 0.008124999 | -0.001280706 | -0.013022583 | 0.00818152 | -0.001530936 |
| 3 | -7.3093E+00 | 0.004510863 | -0.03833963 | 0.003269011 | 0.037087199 | -0.071955187 | 0.033393549 | -0.002875019 |
| 4 | 1.2054E+01 | -0.056946547 | -0.030173308 | -0.035619426 | 0.059416211 | -0.067238207 | 0.02782825 | -0.001445208 |
| 5 | 0.0000E+00 | -0.083578444 | -0.035575375 | -0.060592176 | -0.007492772 | 0.028065076 | 0.003562889 | -0.00226018 |
| 6 | 0.0000E+00 | -0.047923024 | 0.037424835 | -0.14009273 | 0.1529791 | -0.087290183 | 0.020999744 | 2.47361E-06 |
| 7 | 3.2634E+00 | -0.046912062 | 0.05114375 | 0.075117789 | -0.056439929 | -0.01139295 | 0.020901991 | -0.004407813 |
| 8 | -3.1995E-01 | 0.007363048 | -0.035809622 | 0.061955744 | -0.036520736 | 0.018274701 | -0.002882225 | -5.06574E-06 |
| 9 | -1.2146E+01 | 0.012272742 | -0.1952385 | 0.36124319 | -0.43157231 | 0.3016507 | -0.11159027 | 0.016765666 |
| 10 | -1.3531E+01 | -0.16041764 | 0.23689603 | -0.25765774 | 0.171374 | -0.063735663 | 1.24E-02 | -9.86E-04 |
| 11 | -9.0882E+00 | -0.16041764 | 0.03112275 | -0.0022309 | -0.0002711 | 1.39E-05 | 7.62E-06 | -7.15E-07 |
| 12 | -4.7418E+00 | -0.10887968 | 0.016534044 | -0.002962536 | 0.000319191 | -1.76E-05 | 3.97E-07 | -6.50E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.144 | mm | 0.0166 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Some aspheric terms were missing or misread in the file. All are now those of the patent.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.16041764), so one of the two was probably copied by mistake. With the printed numbers rays off
  the axis do not meet in a sharp point. The other lenses of this applicant from the same time have
  the same fault. The number is as printed.
