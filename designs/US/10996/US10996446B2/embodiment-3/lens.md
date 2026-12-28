# Miniature camera lens, 6 elements, 3.355 mm, f/2.2

- lens: US10996446B2/embodiment-3
- source: US10996446B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.355
- f_number: 2.2
- half_field_deg: 41.11
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.355 mm at f/2.2, with a half field of
41.11 degrees.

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
- Half field: 41.11 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 3.051 | 0.215 | 1.671 / 19.243 | 1 in the patent, element 1, asphere |
| 3 | 1.606 | 0.047 | air | 2 in the patent, asphere |
| 4 | 2.151 | 0.24 | 1.903 / 31.005 | 3 in the patent, element 2, asphere |
| 5 | 4.424 | 0.032 | air | 4 in the patent, asphere |
| 6 | 2.537 | 0.467 | 1.545 / 55.987 | 5 in the patent, element 3, asphere |
| 7 | -29.006 | 0.51 | air | 6 in the patent, asphere |
| 8 | -6.101 | 0.349 | 1.535 / 56.093 | 7 in the patent, element 4, asphere |
| 9 | -2.184 | 0.52 | air | 8 in the patent, asphere |
| 10 | -0.781 | 0.238 | 1.671 / 19.243 | 9 in the patent, element 5, asphere |
| 11 | -1.108 | 0.03 | air | 10 in the patent, asphere |
| 12 | 2.25 | 0.983 | 1.883 / 40.765 | 11 in the patent, element 6, asphere |
| 13 | 1.827 | 0.76 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.0689 | -1.5988E-01 | 2.1801E-01 | -2.1405E-01 | 1.3532E-01 | 7.3407E-02 | -1.0321E-01 | -9.6462E-03 |
| 3 | -4.9905 | -1.7831E-01 | 2.5511E-01 | -1.2907E-01 | -4.0445E-01 | 2.6762E-01 | 8.6479E-01 | -9.2697E-01 |
| 4 | 3.8614 | -1.3597E-01 | 1.354E-01 | -2.446E-01 | -7.4386E-02 | -6.3169E-02 | -2.1103E-01 | 3.8084E-01 |
| 5 | -98.251 | 1.4158E-01 | 4.2008E-02 | 5.1197E-02 | -2.8729E-01 | -3.2817E-01 | 2.8395E-01 | 3.3254E-01 |
| 6 | 4.1705 | -8.7324E-02 | 2.5282E-01 | -3.0858E-01 | -7.5703E-02 | 1.0763E-01 | 1.2108E-01 | -2.2856E-01 |
| 7 | 72.614 | -8.8522E-02 | -4.9827E-02 | -4.7301E-02 | 3.2981E-02 | 7.4172E-03 | 6.1916E-02 | -1.6232E-01 |
| 8 | -43.727 | -1.0912E-01 | -3.7001E-02 | -2.6163E-02 | -1.9434E-02 | 8.488E-02 | 5.0192E-02 | -4.6125E-02 |
| 9 | 2.325 | -4.0974E-02 | 1.5059E-02 | -1.851E-02 | -6.0905E-03 | 2.8316E-02 | 3.4586E-02 | -7.1309E-03 |
| 10 | -3.9047 | -8.4931E-02 | -4.9835E-04 | -1.8796E-02 | 7.3509E-03 | 8.3201E-03 | -1.5907E-03 | -4.5109E-03 |
| 11 | -2.914 | -1.6972E-02 | -1.1587E-02 | 7.775E-03 | 3.0197E-03 | 1.1324E-03 | 4.9447E-04 | -4.8189E-04 |
| 12 | -25.447 | -1.0365E-01 | 1.7028E-02 | 6.8614E-04 | 6.0782E-05 | -3.0648E-05 | -2.3623E-05 | 3.5317E-06 |
| 13 | -8.5741 | -5.2145E-02 | 1.1808E-02 | -2.0732E-03 | 1.6748E-04 | 8.9933E-07 | -1.0362E-06 | 3.1635E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.355 | mm | 0.0134 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.11 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
