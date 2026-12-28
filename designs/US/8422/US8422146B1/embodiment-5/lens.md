# Miniature camera lens, 4 elements, 2.83 mm, f/2.65

- lens: US8422146B1/embodiment-5
- source: US8422146B1
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.83
- f_number: 2.65
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Imaging lens assembly". It has
4 elements and 8 aspheric surfaces. The focal length is 2.83 mm at f/2.65, with a half field of 35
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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.22513 | 0.43 | 1.569 / 71.3 | element 1, asphere |
| 2 | 5.1684 | 0.061 | air | asphere |
| 3 | infinity | 0.273 | air | stop |
| 4 | -5.4933 | 0.2 | 1.64 / 23.3 | element 2, asphere |
| 5 | 21.0526 | 0.275 | air | asphere |
| 6 | -2.44614 | 0.85 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.58945 | 0.05 | air | asphere |
| 8 | -31.25 | 0.399 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.7199 | 0.6 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.367 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -8.72302 | 5.85386E-01 | -1.0337E+00 | 1.90472E+00 | -2.54783E+00 | 1.89741E+00 | -1.4288E+00 |
| 2 | -14.5937 | 4.24171E-03 | -4.16171E-01 | 7.53854E-01 | 4.66758E+00 | -3.83481E+01 | 6.55804E+01 |
| 4 | 0.000000000000000178895 | -2.00849E-01 | 5.11806E-01 | -7.77531E+00 | 3.77571E+01 | -9.4861E+01 | 9.35607E+01 |
| 5 | -30 | 3.35027E-02 | -2.46519E-01 | 1.66322E+00 | -6.86968E+00 | 1.48557E+01 | -1.19147E+01 |
| 6 | 7.18988 | -7.0195E-04 | 3.99547E-01 | -1.71906E+00 | 5.49143E+00 | -7.1421E+00 | 3.7024E+00 |
| 7 | -4.0318 | -5.18019E-01 | 9.97164E-01 | -1.4928E+00 | 1.26905E+00 | -3.13582E-01 | -5.23635E-02 |
| 8 | -15.9271 | -1.44445E-01 | 4.04786E-02 | 4.37325E-02 | -2.75077E-02 | 5.1027E-03 | -2.90648E-04 |
| 9 | -7.60698 | -1.67061E-01 | 1.00632E-01 | -4.78807E-02 | 1.116E-02 | -6.44249E-04 | -1.20078E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.83 | mm | 0.0113 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.71 | mm | 0.0217 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.79 | mm | 0.0543 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.23 | mm | 0.00984 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.29 | mm | 0.0103 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
