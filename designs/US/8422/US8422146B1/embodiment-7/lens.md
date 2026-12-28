# Miniature camera lens, 4 elements, 3.18 mm, f/2.82

- lens: US8422146B1/embodiment-7
- source: US8422146B1
- example: Embodiment 7, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.18
- f_number: 2.82
- half_field_deg: 34.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Imaging lens assembly". It has
4 elements and 8 aspheric surfaces. The focal length is 3.18 mm at f/2.82, with a half field of 34.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.43169 | 0.457 | 1.544 / 55.9 | element 1, asphere |
| 2 | -100 | 0.033 | air | asphere |
| 3 | infinity | 0.226 | air | stop |
| 4 | -10.7147 | 0.3 | 1.632 / 23.4 | element 2, asphere |
| 5 | 9.6496 | 0.452 | air | asphere |
| 6 | -1.78525 | 0.763 | 1.53 / 55.8 | element 3, asphere |
| 7 | -0.67048 | 0.349 | air | asphere |
| 8 | -1.17322 | 0.28 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.4213 | 0.4 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.304 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -10.8963 | 4.45023E-01 | -9.6197E-01 | 1.89112E+00 | -2.79181E+00 | 2.09844E+00 | -7.36956E-01 |
| 2 | -100 | -4.26665E-02 | 1.48804E-01 | -1.11896E+00 | 3.64404E+00 | -9.55645E+00 | 1.12748E+01 |
| 4 | 0 | 8.74636E-02 | 9.57056E-01 | -9.39319E+00 | 4.1314E+01 | -9.32008E+01 | 8.52417E+01 |
| 5 | 97.8702 | 2.4161E-01 | -4.85497E-01 | 2.30553E+00 | -7.99861E+00 | 1.27674E+01 | -7.85589E+00 |
| 6 | 4.18496 | -5.84374E-02 | 1.31802E-01 | -1.05988E+00 | 5.09696E+00 | -8.41501E+00 | 5.37291E+00 |
| 7 | -3.95147 | -6.37487E-01 | 1.08254E+00 | -1.5299E+00 | 1.22001E+00 | -3.15281E-01 | -2.85181E-02 |
| 8 | -12.4981 | -1.37801E-01 | 4.85122E-02 | 3.56839E-02 | -2.56507E-02 | 5.94397E-03 | -4.89634E-04 |
| 9 | -7.69532 | -1.69658E-01 | 8.7258E-02 | -3.70885E-02 | 9.0205E-03 | -1.05072E-03 | 4.67146E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.18 | mm | 0.0127 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.6 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.99 | mm | 0.0639 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.64 | mm | 0.0131 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.41 | mm | 0.0113 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
