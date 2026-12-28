# Miniature camera lens, 6 elements, 3.716 mm, f/2.2

- lens: US10830999B2/embodiment-1
- source: US10830999B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.716
- f_number: 2.2
- half_field_deg: 38.38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.716 mm at f/2.2, with a half field of
38.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.385 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.603 | 0.215 | 1.671 / 19.243 | 1 in the patent, element 1, asphere |
| 3 | 1.169 | 0.049 | air | 2 in the patent, asphere |
| 4 | 1.464 | 0.491 | 1.545 / 55.987 | 3 in the patent, element 2, asphere |
| 5 | 9.16 | 0.193 | air | 4 in the patent, asphere |
| 6 | 1.824 | 0.244 | 1.545 / 55.987 | 5 in the patent, element 3, asphere |
| 7 | 2.365 | 0.387 | air | 6 in the patent, asphere |
| 8 | -5.042 | 0.386 | 1.535 / 56.093 | 7 in the patent, element 4, asphere |
| 9 | -2.345 | 0.468 | air | 8 in the patent, asphere |
| 10 | -1.124 | 0.308 | 1.717 / 29.518 | 9 in the patent, element 5, asphere |
| 11 | -1.119 | 0.03 | air | 10 in the patent, asphere |
| 12 | 4.101 | 0.84 | 1.72 / 41.978 | 11 in the patent, element 6, asphere |
| 13 | 1.437 | 0.778 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.4005 | -1.1492E-01 | 5.5012E-02 | -7.1817E-02 | -1.0883E-02 | 3.305E-02 | 9.4877E-02 | -9.5936E-02 |
| 3 | -2.1786 | -1.3424E-01 | 2.1067E-01 | -2.1005E-01 | -2.7235E-01 | 3.2627E-01 | 5.1017E-01 | -5.3007E-01 |
| 4 | 0.84595 | -1.7279E-01 | 1.9664E-01 | -2.1678E-01 | -1.6505E-01 | 1.5636E-01 | 3.2518E-01 | -2.4078E-01 |
| 5 | 99.289 | -1.684E-01 | 1.1171E-01 | -3.3493E-02 | -1.3093E-02 | -8.3351E-02 | -3.8804E-02 | 1.6764E-01 |
| 6 | -1.8662 | -1.7699E-01 | 3.8849E-03 | -5.7359E-02 | 1.1689E-01 | -1.4226E-03 | -3.5263E-01 | 2.9276E-01 |
| 7 | -1.2569 | -9.2706E-02 | -1.1367E-01 | 1.5959E-03 | 9.1796E-02 | -9.6056E-02 | -6.5483E-02 | 5.9871E-02 |
| 8 | 0 | -9.3861E-02 | -1.0901E-02 | -9.9532E-02 | -2.2317E-02 | 5.13E-02 | -2.9424E-03 | -1.7823E-02 |
| 9 | 3.1074 | -7.3591E-02 | 4.4058E-03 | 3.5616E-03 | -3.5857E-02 | 3.1437E-03 | 1.4825E-02 | 1.497E-02 |
| 10 | -3.8102 | -1.1642E-01 | -1.2906E-02 | -3.62E-02 | 7.3947E-03 | 5.7037E-03 | -8.2539E-03 | 5.2586E-03 |
| 11 | -3.5187 | -2.1289E-02 | -2.68E-02 | 6.6462E-03 | 3.3715E-03 | 1.1884E-03 | 2.6359E-04 | -3.3215E-04 |
| 12 | -20.833 | -9.6728E-02 | 2.0585E-02 | -1.168E-05 | -1.2882E-04 | -4.6185E-05 | -1.7921E-05 | 4.2426E-06 |
| 13 | -9.2668 | -4.2666E-02 | 9.0567E-03 | -1.6863E-03 | 1.3801E-04 | 1.5131E-06 | -5.6884E-07 | -4.4334E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.716 | mm | 0.0149 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.385 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
