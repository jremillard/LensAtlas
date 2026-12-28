# Miniature camera lens, 5 elements, 1.76 mm, f/2.6

- lens: US8605367B2/table-19
- source: US8605367B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.76
- f_number: 2.6
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for imaging
pickup". It has 5 elements and 10 aspheric surfaces. The focal length is 1.76 mm at f/2.6, with a
half field of 35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.045 | air | stop |
| 2 | 0.86989 | 0.311 | 1.544 / 55.9 | element 1, asphere |
| 3 | -3.4126 | 0.059 | air | asphere |
| 4 | -9.3526 | 0.2 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.7121 | 0.141 | air | asphere |
| 6 | -41.6667 | 0.187 | 1.544 / 55.9 | element 3, asphere |
| 7 | 12.3305 | 0.074 | air | asphere |
| 8 | -2.55639 | 0.329 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.48484 | 0.06 | air | asphere |
| 10 | 4.0749 | 0.278 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.46686 | 0.3 | air | asphere |
| 12 | infinity | 0.15 | 1.517 / 64.2 |  |
| 13 | infinity | 0.17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.00312 | 5.04694E-02 | -1.47563E+00 | 3.61075E+00 | -9.52596E+01 | -2.53399E+00 | 0 | 0 |
| 3 | 1 | -7.83657E-01 | -6.67662E+00 | 2.21194E+01 | -9.31417E+01 | 1.56329E+02 | 0 | 0 |
| 4 | -90 | -9.944E-01 | -4.50974E+00 | 6.21491E+00 | 8.76492E+01 | 4.80669E+00 | 0 | 0 |
| 5 | -0.876894 | -2.41953E-01 | -2.44557E+00 | 1.18302E+01 | -2.02956E+01 | 4.78919E+01 | 0 | 0 |
| 6 | -1 | -7.09183E-01 | -1.39407E+00 | 3.74196E+00 | -7.21243E-02 | -1.56873E+01 | 0 | 0 |
| 7 | -90 | -5.96689E-01 | -4.43403E-01 | 3.18168E-02 | 4.65925E+00 | 1.37225E+01 | 0 | 0 |
| 8 | 17.3656 | 2.67158E-01 | -3.37294E-01 | 4.22825E+01 | -3.9062E+02 | 1.70267E+03 | -3.78233E+03 | 3.36748E+03 |
| 9 | -3.14363 | -3.54725E-01 | 1.28266E+00 | 1.82868E+01 | -4.66196E+01 | -3.13327E+01 | 1.78353E+02 | -1.35781E+02 |
| 10 | -2.85373 | -1.98111E+00 | 7.66479E+00 | -1.80181E+01 | 2.80639E+01 | -2.74674E+01 | 1.54081E+01 | -3.97282E+00 |
| 11 | -5.18381 | -1.20316E+00 | 3.71005E+00 | -8.4588E+00 | 1.27451E+01 | -1.21383E+01 | 6.49354E+00 | -1.47303E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.76 | mm | 0.00704 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.31 | mm | 0.0105 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.25 | mm | 0.018 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -17.46 | mm | 0.14 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.04 | mm | 0.00832 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
