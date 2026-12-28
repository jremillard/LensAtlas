# Miniature camera lens, 4 elements, 2.352 mm, f/1.8

- lens: US9547154B2/embodiment-2
- source: US9547154B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.352
- f_number: 1.8
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 2.352 mm at
f/1.8, with a half field of 44 degrees.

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
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop |
| 2 | 1.938213716 | 0.671 | 1.544 / 56.09 | element 1, asphere |
| 3 | -13.86250007 | -0.002 | air | asphere |
| 4 | infinity | 0.238 | air |  |
| 5 | -10.24620787 | 0.223 | 1.642 / 22.46 | element 2, asphere |
| 6 | 18.62755924 | 0.16 | air | asphere |
| 7 | -0.850575158 | 0.483 | 1.544 / 56.09 | element 3, asphere |
| 8 | -0.634626709 | 0.026 | air | asphere |
| 9 | 1.326898506 | 0.503 | 1.544 / 56.09 | element 4, asphere |
| 10 | 0.811386372 | 0.323 | air | asphere |
| 11 | infinity | 0.2 | 1.517 / 64.13 |  |
| 12 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -21.77737 | 3.966765E-01 | -1.795462E+00 | 7.459632E+00 | -2.276732E+01 | 3.884892E+01 | -2.873114E+01 | 0 |
| 3 | -1.0231 | -4.104819E-01 | 3.881327E-01 | -2.566679E+00 | 6.682022E+00 | -8.258319E+00 | 3.37603E+00 | 0 |
| 5 | -0.7599347 | -9.969493E-01 | 1.384998E+00 | -1.688135E+01 | 6.177807E+01 | -8.855541E+01 | 4.49446E+01 | 0 |
| 6 | -89.04065 | -2.819491E-01 | 5.198925E-01 | -3.27679E+00 | 6.622781E+00 | -5.332789E+00 | 1.447432E+00 | 0 |
| 7 | -0.3319907 | 9.371477E-01 | 5.954294E-01 | -2.960255E+00 | -3.996158E-01 | 9.46709E+00 | -1.050707E+01 | 3.619412E+00 |
| 8 | -3.433203 | -5.081457E-01 | -2.855486E-01 | 9.830284E+00 | -4.553455E+01 | 1.139317E+02 | -1.697212E+02 | 1.497546E+02 |
| 9 | -0.234334 | -2.848821E-01 | 1.084163E-03 | 1.326129E-01 | -1.356432E-01 | -7.005224E-02 | 2.29625E-01 | -1.796832E-01 |
| 10 | -6.18201 | -5.124499E-02 | 2.352778E-02 | -1.229831E-01 | 2.146638E-01 | -2.037958E-01 | 1.14431E-01 | -3.771172E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -7.178255E+01 | 1.431978E+01 |
| 9 | 6.235645E-02 | -8.333592E-03 |
| 10 | 6.71857E-03 | -4.992218E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.3521 | mm | 0.00941 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.163 | mm | 0.0253 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.176 | mm | 0.0814 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.557 | mm | 0.0205 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.839 | mm | 0.0467 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.0 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element2` (calculated -10.2653): the patent's element focal lengths are
  computed at its 555 nm reference wavelength, while the listed indices/Abbe numbers look like
  d-line values; the high-dispersion 1.642 element differs by about 0.9%.
