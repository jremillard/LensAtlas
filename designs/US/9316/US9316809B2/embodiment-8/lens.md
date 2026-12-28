# Miniature camera lens, 4 elements, 2.86 mm, f/2.52

- lens: US9316809B2/embodiment-8
- source: US9316809B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.86
- f_number: 2.52
- half_field_deg: 34.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
imaging device and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
2.86 mm at f/2.52, with a half field of 34.2 degrees.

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
- Half field: 34.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.194 | 0.407 | 1.544 / 55.9 | element 1, asphere |
| 2 | 100 | -0.009 | air | asphere |
| 3 | infinity | 0.239 | air | stop |
| 4 | -1.403 | 0.279 | 1.634 / 23.8 | element 2, asphere |
| 5 | -2.642 | 0.63 | air | asphere |
| 6 | -1.272 | 0.234 | 1.583 / 30.2 | element 3, asphere |
| 7 | -6.187 | 0.05 | air | asphere |
| 8 | 0.751 | 0.869 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.193 | 0.5 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.242 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.2085 | 6.4882E-02 | 3.3052E-02 | -3.5867E-01 | -2.2921E-01 | 2.852E-01 | -1.6885E+00 | -7.6881E+00 |
| 2 | 1 | 2.4474E-02 | -2.371E+00 | 1.4707E+01 | -4.989E+01 | 5.8625E+01 | -1.0796E-01 | 2.193E-02 |
| 4 | -8.116 | -4.5499E-02 | -2.3708E-02 | -7.8064E-01 | -3.2891E+00 | 2.5096E+01 | -4.1574E+01 | 1.5163E-01 |
| 5 | -51.158 | 2.0764E-01 | 6.299E-02 | 2.0278E-01 | -2.8328E-01 | -1.3547E-01 | 1.0972E+00 | 1.113E-01 |
| 6 | -32.927 | 3.3238E-01 | -1.7401E-01 | -1.2819E+00 | 3.713E+00 | -4.7233E+00 | 2.9299E+00 | -7.3617E-01 |
| 7 | -1 | -7.3527E-02 | 6.3345E-01 | -1.8029E+00 | 2.812E+00 | -2.4759E+00 | 1.1265E+00 | -2.0798E-01 |
| 8 | -7.0885 | -1.1193E-02 | -1.9421E-01 | 2.6267E-01 | -1.6766E-01 | 5.9361E-02 | -1.1091E-02 | 8.5024E-04 |
| 9 | -2.7855 | -1.2426E-01 | 5.0701E-02 | -1.0981E-02 | 6.5719E-04 | -7.5114E-06 | 4.5039E-05 | -6.5822E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.86 | mm | 0.0114 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.22 | mm | 0.0178 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.17 | mm | 0.0414 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.79 | mm | 0.0223 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.2 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
