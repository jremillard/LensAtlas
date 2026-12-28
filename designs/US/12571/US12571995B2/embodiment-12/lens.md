# Miniature camera lens, 4 elements, 8.64 mm, f/2.05

- lens: US12571995B2/embodiment-12
- source: US12571995B2
- example: Embodiment 12, TABLE-US-00044 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.64
- f_number: 2.05
- half_field_deg: 13.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 8.64 mm at f/2.05, with a half field of 13.1 degrees.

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
- Half field: 13.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.074 | air | stop |
| 2 | 2.5365 | 1.982 | 1.545 / 56.1 | element 1, asphere |
| 3 | -7.4508 | 0.182 | air | asphere |
| 4 | 7.7304 | 0.313 | 1.614 / 25.6 | element 2, asphere |
| 5 | 1.9574 | 1.07 | air | asphere |
| 6 | infinity | 0.1 | 1.517 / 64.2 |  |
| 7 | infinity | 1.088 | air |  |
| 8 | infinity | 0.466 | air |  |
| 9 | -7.7179 | 0.558 | 1.686 / 18.4 | element 3, asphere |
| 10 | -5.0896 | 0.029 | air | asphere |
| 11 | -5.4036 | 0.569 | 1.544 / 56 | element 4, asphere |
| 12 | -55.0839 | 0.492 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.934 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.571607 | 3.39653681E-02 | -6.19221093E-03 | 1.55558148E-03 | -2.14528631E-04 | 1.38491676E-05 | 3.23982577E-07 | 0 |
| 3 | -18.45429 | 7.25195018E-04 | 6.90627133E-03 | -3.77745226E-03 | 1.0013312E-03 | -1.27580327E-04 | 5.97308578E-06 | 0 |
| 4 | 5.480658 | -1.05521135E-01 | 8.21520701E-02 | -4.12732867E-02 | 1.27198123E-02 | -2.13320931E-03 | 1.46312273E-04 | 0 |
| 5 | -6.474913 | -1.8815E-02 | 3.07096865E-02 | -3.43550553E-03 | -6.74062362E-03 | 4.10517055E-03 | -6.19568271E-04 | 0 |
| 9 | -8.281599 | -6.27554935E-02 | 7.74768024E-02 | -2.53326317E-01 | 4.2869112E-01 | -4.54500888E-01 | 2.9923688E-01 | -1.17292023E-01 |
| 10 | -12.97406 | -1.98398982E-01 | 5.64597814E-01 | -1.15872239E+00 | 1.43859549E+00 | -1.12970087E+00 | 5.62759798E-01 | -1.71678548E-01 |
| 11 | 8.838421 | -2.20480217E-01 | 7.07532291E-01 | -1.39976068E+00 | 1.70799165E+00 | -1.3217627E+00 | 6.50325966E-01 | -1.96621636E-01 |
| 12 | 98.99919 | -4.53396228E-02 | 2.47517412E-02 | -2.57663565E-02 | 2.0024868E-02 | -1.04153732E-02 | 3.37121328E-03 | -6.35085125E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 9 | 2.44581218E-02 | -2.00006336E-03 |
| 10 | 2.90549459E-02 | -2.06972546E-03 |
| 11 | 3.31587013E-02 | -2.37328502E-03 |
| 12 | 5.9735321E-05 | -1.80360874E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.64 | mm | 0.0346 | printed | TABLE-US-00044 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.73 | mm | 0.0298 | printed | TABLE-US-00044 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.36 | mm | 0.0349 | printed | TABLE-US-00044 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 20.05 | mm | 0.16 | printed | TABLE-US-00044 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.06 | mm | 0.0885 | printed | TABLE-US-00044 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- The image-side surface of lens 3 is a metasurface (surface 7), as is its object side (surface 6);
  its phase profile cannot be represented and the surface is flat here.
