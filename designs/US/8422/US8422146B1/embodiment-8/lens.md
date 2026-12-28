# Miniature camera lens, 4 elements, 2.18 mm, f/2.46

- lens: US8422146B1/embodiment-8
- source: US8422146B1
- example: Embodiment 8, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.18
- f_number: 2.46
- half_field_deg: 36.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Imaging lens assembly". It has
4 elements and 8 aspheric surfaces. The focal length is 2.18 mm at f/2.46, with a half field of 36.6
degrees.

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
- Half field: 36.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.06 | air | stop |
| 2 | 1.2112 | 0.394 | 1.544 / 55.9 | element 1, asphere |
| 3 | -15.2411 | 0.211 | air | asphere |
| 4 | -2.86756 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 8.5477 | 0.192 | air | asphere |
| 6 | -2.29365 | 0.548 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.46809 | 0.1 | air | asphere |
| 8 | -99.3158 | 0.3 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.56855 | 0.3 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.388 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.453302 | -3.19143E-02 | -7.21294E-01 | 4.00153E+00 | -1.56728E+01 | -2.51885E+00 | -3.18611E-02 | 0 |
| 3 | -12.5939 | -3.45097E-01 | -1.26079E+00 | 1.36608E+00 | -4.96512E+00 | -3.52856E-01 | -8.49511E+00 | 0 |
| 4 | 10.1343 | -5.20527E-01 | -2.12019E+00 | 1.45118E+00 | 8.58752E+00 | -1.36323E+00 | 0 | 0 |
| 5 | -1 | -1.22136E-02 | -6.76718E-01 | -1.26351E+00 | 6.25174E+00 | -3.79937E+00 | 0 | 0 |
| 6 | 1.50091 | 1.63334E-01 | 3.98815E-01 | 1.75515E+00 | -1.35372E+01 | 2.70638E+01 | -1.5223E+01 | -3.66533E+00 |
| 7 | -3.1522 | -5.91292E-01 | 1.20848E+00 | -9.45887E-01 | 9.66313E-01 | 1.51969E+00 | -1.42172E+00 | -9.43446E-01 |
| 8 | -1 | -1.66797E-01 | -4.37171E-02 | 2.88498E-01 | -1.62476E-01 | -2.47874E-03 | 2.38101E-02 | -4.86871E-03 |
| 9 | -6.61295 | -3.15247E-01 | 3.30492E-01 | -3.22534E-01 | 2.20748E-01 | -9.35003E-02 | 2.07768E-02 | -1.5839E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.18 | mm | 0.00872 | printed | TABLE-US-00022 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.08 | mm | 0.0166 | printed | TABLE-US-00022 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.33 | mm | 0.0266 | printed | TABLE-US-00022 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.98 | mm | 0.00784 | printed | TABLE-US-00022 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.04 | mm | 0.00832 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
