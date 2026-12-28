# Miniature camera lens, 5 elements, 1.88 mm, f/2.45

- lens: US8934180B2/embodiment-2
- source: US8934180B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.88
- f_number: 2.45
- half_field_deg: 42.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 1.88 mm at f/2.45, with a half field
of 42.6 degrees.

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
- Half field: 42.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.038 | air | stop |
| 2 | 1.368 | 0.34 | 1.544 / 55.9 | element 1, asphere |
| 3 | -4.015 | 0.075 | air | asphere |
| 4 | -2.843 | 0.326 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.523 | 0.162 | air | asphere |
| 6 | -0.644 | 0.223 | 1.639 / 23.5 | element 3, asphere |
| 7 | -1.543 | 0.03 | air | asphere |
| 8 | -5.263 | 0.303 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.152 | 0.062 | air | asphere |
| 10 | 0.619 | 0.317 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.452 | 0.45 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.216 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -6.1481 | 1.0395E-01 | -1.9222E+00 | 7.9474E+00 | -4.2722E+01 | -6.3949E+01 | 5.4655E+02 | -9.7657E+02 |
| 3 | 9.4348 | -7.7943E-01 | -1.8662E+00 | 3.1506E-01 | 9.2736E+00 | -6.1336E+01 | 5.6165E+01 | 8.8938E-01 |
| 4 | -0.69408 | -9.1371E-01 | 1.1373E+00 | -2.8802E+01 | 1.7709E+02 | -5.6045E+02 | 7.7262E+02 | -7.1099E-02 |
| 5 | -24.401 | -1.6153E+00 | 9.4052E-01 | -3.4411E+00 | 1.2051E+01 | 9.6965E-01 | -2.278E+01 | -1.5101E+01 |
| 6 | -1.1167 | -2.061E+00 | 5.3342E+00 | -3.3705E+00 | 3.4375E+01 | -1.1605E+02 | 1.0846E+02 | -1.1963E+01 |
| 7 | -1.4658 | -1.3573E+00 | 3.2777E+00 | -6.5027E-01 | -2.3408E+00 | 3.7763E+00 | -4.2222E+00 | 2.6677E+00 |
| 8 | 23.068 | 2.353E+00 | -1.1152E+01 | 3.4741E+01 | -7.3694E+01 | 8.8055E+01 | -4.5346E+01 | 8.6201E-01 |
| 9 | -0.91786 | 2.3417E+00 | -4.1777E+00 | 2.27E+00 | 2.0709E+00 | -3.6651E+00 | 1.8539E+00 | -2.984E-01 |
| 10 | -1.7895 | -1.4174E+00 | 2.845E+00 | -4.1957E+00 | 3.7273E+00 | -1.918E+00 | 5.2787E-01 | -5.9031E-02 |
| 11 | -3.4218 | -5.3828E-01 | 8.4225E-01 | -1.0536E+00 | 7.9186E-01 | -3.454E-01 | 7.7092E-02 | -6.8118E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.88 | mm | 0.00752 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.92 | mm | 0.0154 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.54 | mm | 0.0443 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.92 | mm | 0.0154 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.64 | mm | 0.0211 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.24 | mm | 0.0739 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
