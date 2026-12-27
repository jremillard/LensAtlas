# Miniature camera lens, 5 elements, 2.85 mm, f/2.2

- lens: US8913329B1/embodiment-1
- source: US8913329B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.85
- f_number: 2.2
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 2.85 mm at f/2.2, with a half field of 38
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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.419 | 0.508 | 1.565 / 54.5 | element 1, asphere |
| 2 | 5.82 | 0.12 | air | asphere |
| 3 | infinity | 0.131 | air | stop |
| 4 | -5.338 | 0.303 | 1.585 / 54.5 | element 2, asphere |
| 5 | -4.513 | 0.195 | air | asphere |
| 6 | 47.819 | 0.249 | 1.64 / 23.3 | element 3, asphere |
| 7 | 5.861 | 0.166 | air | asphere |
| 8 | -1.568 | 0.61 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.628 | 0.289 | air | asphere |
| 10 | -17.129 | 0.281 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.893 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -11.21 | 4.5726E-01 | -7.7316E-01 | 1.1074E+00 | -8.834E-01 | 9.4538E-02 | 1.5705E-01 | 0 |
| 2 | 12.621 | -4.9879E-02 | 6.7068E-02 | -6.8397E-01 | 1.8059E+00 | -2.4211E+00 | 1.4344E+00 | 0 |
| 4 | 15.262 | -1.0294E-01 | 1.7431E-02 | 2.7726E-01 | -2.2978E+00 | 6.3321E+00 | -6.1825E+00 | 0 |
| 5 | 15.063 | -3.4455E-01 | 1.6004E-01 | 4.8691E-01 | -3.0677E+00 | 6.8271E+00 | -5.0912E+00 | 0 |
| 6 | 20 | -1.048E+00 | 1.4332E+00 | -8.795E+00 | 2.0366E+01 | -1.5113E+01 | 0 | 0 |
| 7 | 9.857 | -4.2255E-01 | -9.3864E-01 | 5.9641E+00 | -1.8829E+01 | 3.1819E+01 | -2.6485E+01 | 8.3698E+00 |
| 8 | -30 | -6.4997E-01 | 1.5618E+00 | -2.261E+00 | 1.148E+00 | 1.0464E+00 | -1.0879E+00 | 0 |
| 9 | -3.3273 | -6.0498E-01 | 9.7691E-01 | -1.5967E+00 | 1.9445E+00 | -1.078E+00 | 2.1093E-01 | 0 |
| 10 | 20 | -2.6656E-01 | 2.297E-01 | -1.7223E-01 | 8.4225E-02 | -1.9835E-02 | 1.7243E-03 | 0 |
| 11 | -7.7132 | -2.2124E-01 | 1.9114E-01 | -1.2808E-01 | 5.0118E-02 | -1.0472E-02 | 8.947E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.85 | mm | 0.0114 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.19 | mm | 0.0255 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 45.66 | mm | 0.365 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.47 | mm | 0.0838 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.57 | mm | 0.0126 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.58 | mm | 0.0126 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element2` (calculated 43.9568). The patent means something else, or the number was misread.
