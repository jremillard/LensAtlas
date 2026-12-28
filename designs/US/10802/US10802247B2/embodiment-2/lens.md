# Miniature camera lens, 6 elements, 3.978 mm, f/2

- lens: US10802247B2/embodiment-2
- source: US10802247B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.978
- f_number: 2
- half_field_deg: 41.44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.978 mm at f/2, with a half field of
41.44 degrees.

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
- Half field: 41.44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.229 | air | stop in the patent, stop |
| 2 | 1.998 | 0.276 | 1.6522 / 56.3 | 1 in the patent, element 1, asphere |
| 3 | 2.205 | 0.165 | air | 2 in the patent, asphere |
| 4 | 2.479 | 0.545 | 1.514 / 56.8 | 3 in the patent, element 2, asphere |
| 5 | 9.164 | 0.304 | air | 4 in the patent, asphere |
| 6 | 312.601 | 0.22 | 1.6674 / 24.51 | 5 in the patent, element 3, asphere |
| 7 | -67.813 | 0.179 | air | 6 in the patent, asphere |
| 8 | -3.091 | 0.644 | 1.7057 / 70 | 7 in the patent, element 4, asphere |
| 9 | -1.627 | 0.094 | air | 8 in the patent, asphere |
| 10 | -1.318 | 0.263 | 1.614 / 25.6 | 9 in the patent, element 5, asphere |
| 11 | -2.622 | 0.444 | air | 10 in the patent, asphere |
| 12 | 1.331 | 0.795 | 1.5012 / 47.28 | 11 in the patent, element 6, asphere |
| 13 | 1.180775 | 0.69 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.675 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.38637 | -1.4016349E-02 | 6.294726E-03 | -1.3290761E-02 | 1.3514176E-02 | -9.234984E-03 | 3.353244E-03 | -1.121559E-03 |
| 3 | -0.013939 | -1.8676327E-02 | -6.696302E-03 | 5.072229E-03 | -9.13201E-04 | -9.86086E-03 | 5.289874E-03 | -2.781235E-03 |
| 4 | -9.1499 | 4.2497284E-02 | -4.4962546E-02 | -9.645415E-03 | 3.7994351E-02 | -6.1767924E-02 | 2.9596692E-02 | -1.040607E-02 |
| 5 | 38.368 | -5.0220368E-02 | -3.6039745E-02 | -3.758921E-02 | 4.9628928E-02 | -6.2078072E-02 | 2.5288162E-02 | -4.14658E-04 |
| 6 | 0 | -8.9732171E-02 | -4.548699E-02 | -5.0793971E-02 | -4.49176E-03 | 2.6635055E-02 | 3.194459E-03 | -2.457295E-03 |
| 7 | 2426.3 | -6.0224051E-02 | 4.7541963E-02 | -1.4056245E-01 | 1.5067355E-01 | -8.722983E-02 | 2.025426E-02 | 1.13596E-04 |
| 8 | 3.9731 | -2.1275277E-02 | 3.5725422E-02 | 6.4185478E-02 | -5.9443295E-02 | -1.2676979E-02 | 2.171556E-02 | -4.138065E-03 |
| 9 | -0.25834 | 5.863801E-03 | -3.4874266E-02 | 5.6116904E-02 | -3.7491524E-02 | 1.5524972E-02 | -2.838244E-03 | 2.35165E-05 |
| 10 | -2.5984 | 7.321717E-03 | -1.8383017E-01 | 3.6669658E-01 | -4.3443116E-01 | 3.0403895E-01 | -1.1054029E-01 | 1.5832062E-02 |
| 11 | -1.7809 | -1.5386641E-01 | 2.4462998E-01 | -2.5679451E-01 | 1.7092216E-01 | -6.3895241E-02 | 1.24E-02 | -9.56E-04 |
| 12 | -5.9464 | -1.5386641E-01 | 2.5982496E-02 | -1.981475E-03 | -2.19055E-04 | 1.7E-05 | 7.11E-06 | -7.12E-07 |
| 13 | -3.6338 | -1.1214598E-01 | 1.6536535E-02 | -2.863353E-03 | 3.01347E-04 | -1.79E-05 | 4.1E-07 | 2.52E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.978 | mm | 0.0159 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.44 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
