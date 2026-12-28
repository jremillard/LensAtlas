# Miniature camera lens, 3 elements, 4.24 mm, f/3.1

- lens: US8570667B2/table-16
- source: US8570667B2
- example: Table 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.24
- f_number: 3.1
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
capture". It has 3 elements and 6 aspheric surfaces. The focal length is 4.24 mm at f/3.1, with a
half field of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | -31.1868 | 1.501 | 1.544 / 55.9 | element 1, asphere |
| 3 | -1.59952 | 0.912 | air | asphere |
| 4 | -0.50644 | 0.375 | 1.65 / 21.4 | element 2, asphere |
| 5 | -1.00725 | 0.091 | air | asphere |
| 6 | 2.29113 | 1.188 | 1.535 / 56.3 | element 3, asphere |
| 7 | -4.9891 | 1.4 | air | asphere |
| 8 | infinity | 0.4 | 1.517 / 64.2 |  |
| 9 | infinity | 1.458 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1 | -5.51006E-02 | 8.51228E-02 | -3.80836E-01 | 9.9066E-01 | -1.79781E+00 | 1.39897E+00 | 0 |
| 3 | -0.784675 | -2.11054E-02 | 2.08105E-03 | -5.36799E-03 | -8.8522E-03 | 5.3488E-02 | -5.96796E-02 | 1.90549E-02 |
| 4 | -1.72288 | -3.94183E-02 | 3.30362E-02 | 1.15165E-02 | -6.76899E-03 | -4.09736E-03 | -6.18774E-06 | 0 |
| 5 | -2.91791 | -2.05621E-02 | 1.04038E-02 | -3.81563E-03 | 3.97959E-04 | 2.16682E-04 | -1.75522E-04 | 0 |
| 6 | -14.4191 | 1.06597E-02 | -1.3082E-03 | -3.05861E-04 | -1.87208E-04 | 1.47549E-05 | -4.23196E-07 | 0 |
| 7 | 0 | 4.60264E-02 | -3.47428E-03 | -4.00153E-04 | -2.18625E-04 | 5.70965E-05 | -3.21434E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.24 | mm | 0.017 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.04 | mm | 0.0243 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.22 | mm | 0.0178 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.11 | mm | 0.0249 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
