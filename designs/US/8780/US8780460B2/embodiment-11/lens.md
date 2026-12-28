# Miniature camera lens, 5 elements, 1.9 mm, f/2.87

- lens: US8780460B2/embodiment-11
- source: US8780460B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.9
- f_number: 2.87
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system". It has
5 elements and 10 aspheric surfaces. The focal length is 1.9 mm at f/2.87, with a half field of 38.7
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
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.053 | air | stop |
| 2 | 2.617 | 0.331 | 1.535 / 56.3 | element 1, asphere |
| 3 | -2.697 | 0.127 | air | asphere |
| 4 | 4.566 | 0.224 | 1.633 / 23.4 | element 2, asphere |
| 5 | -88.838 | 0.113 | air | asphere |
| 6 | -0.845 | 0.496 | 1.535 / 56.3 | element 3, asphere |
| 7 | -0.502 | 0.07 | air | asphere |
| 8 | -0.507 | 0.19 | 1.633 / 23.4 | element 4, asphere |
| 9 | -0.766 | 0.035 | air | asphere |
| 10 | 0.809 | 0.356 | 1.583 / 30.2 | element 5, asphere |
| 11 | 0.504 | 0.5 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.263 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -19.327 | -3.601E-01 | -1.4276E+00 | -3.5293E+00 | -1.9519E+01 | -3.1962E+01 | -1.4226E+00 | 0 |
| 3 | -64.004 | -2.1781E+00 | 1.7028E+00 | -7.4043E+00 | 1.059E+01 | 3.5353E+01 | -2.1633E+02 | 0 |
| 4 | -100 | -1.6314E+00 | -3.8897E+00 | -5.7132E+00 | 7.8698E+01 | -1.8632E+02 | 2.8253E+02 | 0 |
| 5 | -100 | -1.8127E-01 | -4.3548E+00 | 7.5315E+00 | 1.1192E+01 | -6.146E+01 | 7.7158E+01 | 0 |
| 6 | -5.7421 | -3.7633E-01 | 1.2827E-01 | 5.3707E+00 | -8.9582E+00 | -5.9764E+00 | 3.418E+01 | -2.9764E+01 |
| 7 | -0.69933 | 6.2986E-01 | -7.813E-01 | 3.6553E+00 | -3.6905E+00 | 4.5351E+00 | -4.8811E+00 | 0 |
| 8 | -4.1026 | 5.7456E-01 | -7.6347E-01 | 4.429E+00 | -2.0104E+01 | 3.6864E+01 | -3.0724E+01 | 7.783E+00 |
| 9 | -7.9133 | 6.7856E-01 | 9.044E-01 | -5.367E+00 | 9.1903E+00 | -8.1415E+00 | 3.6159E+00 | -5.6624E-01 |
| 10 | -0.874165 | -1.47633E+00 | 3.93063E+00 | -8.11682E+00 | 1.08178E+01 | -8.78014E+00 | 3.94115E+00 | -7.50631E-01 |
| 11 | -4.2133 | -4.4994E-01 | 1.1148E+00 | -1.9547E+00 | 2.0786E+00 | -1.3083E+00 | 4.4608E-01 | -6.366E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.9 | mm | 0.051 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.54 | mm | 0.0203 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.87 | mm | 0.055 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.54 | mm | 0.0123 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.32 | mm | 0.0266 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.02 | mm | 0.0322 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
