# Miniature camera lens, 4 elements, 2.64 mm, f/2.2

- lens: US9442268B2/embodiment-4
- source: US9442268B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.64
- f_number: 2.2
- half_field_deg: 34.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Annular optical element and
optical photographing lens assembly". It has 4 elements and 8 aspheric surfaces. The focal length is
2.64 mm at f/2.2, with a half field of 34.2 degrees.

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
- Half field: 34.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.145 | air | stop |
| 2 | 1.108 | 0.505 | 1.544 / 55.9 | element 1, asphere |
| 3 | -6.351 | 0.03 | air | asphere |
| 4 | -16.29 | 0.23 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.334 | 0.462 | air | asphere |
| 6 | -1.162 | 0.429 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.772 | 0.039 | air | asphere |
| 8 | 1.225 | 0.359 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.657 | 0.42 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.433 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1224 | 2.1855E-02 | 5.4404E-01 | -3.4162E+00 | 8.4391E+00 | -8.1402E+00 | -6.5867E+00 | 0 |
| 3 | -3.6097 | 1.9071E-01 | -1.893E+00 | -2.1829E-01 | 8.6873E+00 | -1.2632E+01 | 2.5601E+00 | 0 |
| 4 | -1.6317 | 3.5292E-01 | -1.7884E+00 | -1.3962E+00 | 1.1251E+01 | -9.2786E+00 | 0 | 0 |
| 5 | -7.4686 | 4.5977E-01 | -9.2902E-01 | 2.1864E+00 | -4.3154E+00 | 5.9596E+00 | 0 | 0 |
| 6 | -12.598 | -2.3096E-01 | -2.8377E+00 | 1.4534E+01 | -3.6434E+01 | 3.7382E+01 | 2.05E+01 | -5.8265E+01 |
| 7 | -3.9151 | -8.4683E-01 | 1.2972E+00 | -1.5047E+00 | 8.3131E-01 | 1.6276E+00 | -1.5594E+00 | 0 |
| 8 | -0.95638 | -1.5708E+00 | 2.5735E+00 | -2.6162E+00 | 1.6897E+00 | -6.5295E-01 | 1.359E-01 | -1.1562E-02 |
| 9 | -4.5366 | -6.2828E-01 | 9.0508E-01 | -9.3589E-01 | 6.3633E-01 | -2.7145E-01 | 6.4125E-02 | -6.1269E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.64 | mm | 0.0106 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.78 | mm | 0.0142 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.21 | mm | 0.0257 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.05 | mm | 0.0244 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.35 | mm | 0.0268 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
