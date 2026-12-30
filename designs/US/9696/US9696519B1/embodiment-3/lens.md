# Wide-angle lens, 5 elements, 1.53 mm, f/2.3

- lens: US9696519B1/embodiment-3
- source: US9696519B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.53
- f_number: 2.3
- half_field_deg: 62
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly,
image capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 1.53 mm at f/2.3, with a half field of 62 degrees.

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
- Half field: 62.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.154 | 0.355 | 1.535 / 55.8 | element 1, asphere |
| 2 | 6.814 | 0.967 | air | asphere |
| 3 | infinity | 0.025 | air | stop |
| 4 | 3.138 | 0.626 | 1.544 / 56 | element 2, asphere |
| 5 | -1.043 | 0.035 | air | asphere |
| 6 | -3.893 | 0.25 | 1.535 / 55.8 | element 3, asphere |
| 7 | 2.144 | 0.142 | air | asphere |
| 8 | 2.656 | 0.997 | 1.535 / 55.8 | element 4, asphere |
| 9 | -0.795 | 0.035 | air | asphere |
| 10 | 1.977 | 0.283 | 1.66 / 20.4 | element 5, asphere |
| 11 | 0.647 | 0.45 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.643 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -28.974 | 2.9643E-01 | -2.1472E-01 | 1.088E-01 | -2.8884E-02 | 2.8959E-03 | 0 | 0 |
| 2 | -90 | 7.6545E-01 | -6.1991E-01 | 1.1538E+00 | -1.4394E+00 | 1.2542E+00 | 0 | 0 |
| 4 | 20 | -2.7076E-01 | -3.099E-01 | 6.604E-01 | -6.835E+00 | 0 | 0 | 0 |
| 5 | -1.1003 | -4.2096E-01 | -1.6826E-01 | 1.3207E+01 | -6.2038E+01 | 1.1287E+02 | -8.0175E+01 | 0 |
| 6 | -3.231 | -1.2722E+00 | 5.4884E+00 | -1.0259E+01 | 8.8313E+00 | -3.3043E+00 | 4.0348E-01 | 0 |
| 7 | -0.19457 | -7.8879E-01 | 1.5941E+00 | -1.6685E+00 | 1.0163E+00 | -4.0366E-01 | 7.6169E-02 | 0 |
| 8 | -2.6496 | -4.2643E-02 | -6.2078E-02 | 4.4639E-02 | 1.5325E-02 | -1.595E-02 | 4.2082E-03 | -4.557E-04 |
| 9 | -0.93538 | 8.8807E-01 | -2.2363E+00 | 3.6782E+00 | -3.5168E+00 | 1.7078E+00 | -3.191E-01 | 0 |
| 10 | -34.941 | -1.0295E-01 | -1.3177E+00 | 2.3456E+00 | -2.1004E+00 | 9.328E-01 | -1.5584E-01 | 0 |
| 11 | -4.2829 | -3.7312E-01 | 2.576E-01 | -1.0807E-01 | 8.743E-03 | 1.3967E-02 | -6.1205E-03 | 8.089E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.53 | mm | 0.00612 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.02 | mm | 0.0242 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.52 | mm | 0.0122 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.55 | mm | 0.0204 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.27 | mm | 0.0102 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.59 | mm | 0.0127 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A16 of surfaces 9, 11 are
  placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
