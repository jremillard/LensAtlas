# Wide-angle lens, 5 elements, 1.54 mm, f/2.7

- lens: US8736980B2/embodiment-9
- source: US8736980B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.54
- f_number: 2.7
- half_field_deg: 48.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It has 5
elements and 10 aspheric surfaces. The focal length is 1.54 mm at f/2.7, with a half field of 48.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.973 | 0.702 | 1.634 / 23.8 | element 1, asphere |
| 2 | -24.27 | 0.288 | air | asphere |
| 3 | 22.882 | 0.23 | 1.535 / 56.3 | element 2, asphere |
| 4 | 6.941 | 0.018 | air | asphere |
| 5 | infinity | 0.125 | air | stop |
| 6 | 2.371 | 0.709 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.636 | 0.234 | air | asphere |
| 8 | -0.308 | 0.23 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.948 | 0.03 | air | asphere |
| 10 | 0.485 | 0.533 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.006 | 0.5 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.207 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.2876 | 1.0098E-01 | -3.8508E-02 | 7.5953E-03 | 9.0579E-03 | -6.1874E-03 | 1.4047E-03 | 0 |
| 2 | 2 | 1.506E-01 | -7.5024E-02 | -2.749E-01 | 1.2773E+00 | -1.8455E+00 | 1.045E+00 | 0 |
| 3 | -20 | -7.2811E-01 | -7.3121E-01 | 1.6469E+01 | -5.0129E+01 | 3.5927E+01 | 8.5776E-07 | 0 |
| 4 | 2 | -1.2215E+00 | -1.4354E+00 | 7.019E+01 | -3.6789E+02 | 3.7781E+01 | 4.2302E-08 | 0 |
| 6 | -17.913 | -9.0285E-01 | 2.0984E+00 | -4.0131E+01 | 2.4721E+02 | -6.365E+02 | 8.1414E+02 | 0 |
| 7 | -6.4354 | -2.7812E+00 | 8.2883E+00 | -2.2114E+01 | 3.4043E+01 | -3.8393E+01 | 3.5783E+01 | 0 |
| 8 | -3.4325 | -3.2196E+00 | 1.9195E+01 | -5.7235E+01 | 9.6634E+01 | -7.7242E+01 | 1.514E+01 | 0 |
| 9 | -0.20112 | -7.3248E-01 | 6.873E+00 | -1.5884E+01 | 2.0755E+01 | -1.4793E+01 | 4.4346E+00 | 0 |
| 10 | -6.6643 | 2.0636E-02 | -4.6387E-01 | 7.9176E-01 | -8.0496E-01 | 4.7192E-01 | -1.4143E-01 | 1.6762E-02 |
| 11 | -0.78604 | -3.0108E-01 | -2.0589E-01 | 5.8891E-01 | -6.0764E-01 | 3.2692E-01 | -9.1907E-02 | 1.0594E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.54 | mm | 0.00616 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -38.12 | mm | 0.305 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -18.73 | mm | 0.15 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.83 | mm | 0.00664 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.26 | mm | 0.0101 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
