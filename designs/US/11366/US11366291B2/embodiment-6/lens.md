# Miniature camera lens, 3 elements, 2.16 mm, f/2.44

- lens: US11366291B2/embodiment-6
- source: US11366291B2
- example: Embodiment 6, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.16
- f_number: 2.44
- half_field_deg: 35.74
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 3 elements and 6 aspheric surfaces. The focal length is 2.16 mm at f/2.44, with a half field
of 35.74 degrees.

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
- Half field: 35.74 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.042 | air | stop in the patent, stop |
| 2 | 1.029 | 0.569 | 1.5397 / 55.85 | 1 in the patent, element 1, asphere |
| 3 | -13.85 | 0.318 | air | 2 in the patent, asphere |
| 4 | -0.606 | 0.15 | 1.686 / 31.05 | 3 in the patent, element 2, asphere |
| 5 | -1.252 | 0.308 | air | 4 in the patent, asphere |
| 6 | 0.997 | 0.818 | 1.6634 / 53.17 | 5 in the patent, element 3, asphere |
| 7 | 1.605 | 0.3 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 | 7 in the patent |
| 9 | infinity | 0.206 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.58043 | 1.8396E-01 | -1.7481E+01 | 4.8475E+02 | -8.1761E+03 | 8.5502E+04 | -5.6129E+05 | 2.2485E+06 |
| 3 | 87.483 | -7.397E-01 | 1.7548E+00 | -5.1417E+01 | 5.131E+02 | -2.6722E+03 | 4.8903E+03 | 1.7066E+04 |
| 4 | 0.078665 | -1.8913E+00 | -3.0111E+01 | 1.1063E+03 | -1.6517E+04 | 1.537E+05 | -8.9186E+05 | 3.1269E+06 |
| 5 | 1.4949 | -1.9798E+00 | -2.1215E+01 | 6.7773E+02 | -7.9997E+03 | 5.6382E+04 | -2.4502E+05 | 6.437E+05 |
| 6 | -9.7389 | -2.2267E-01 | -9.3801E-02 | 1.6564E+00 | -3.9078E+00 | 4.8465E+00 | -3.6015E+00 | 1.6105E+00 |
| 7 | -1.6515 | -2.7938E-01 | -1.0503E-01 | 7.8603E-01 | -1.2014E+00 | 1.0283E+00 | -5.4849E-01 | 1.7992E-01 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -5.0211E+06 | 4.7855E+06 |
| 3 | -9.7073E+04 | 1.3185E+05 |
| 4 | -6.0761E+06 | 5.0381E+06 |
| 5 | -9.4049E+05 | 5.8812E+05 |
| 6 | -4.0003E-01 | 4.2398E-02 |
| 7 | -3.306E-02 | 2.5911E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.16 | mm | 0.00864 | printed | TABLE-US-00021 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.74 deg | 1.75 | mm | 0.035 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
