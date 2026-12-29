# Miniature camera lens, 3 elements, 3.988 mm, f/2.56

- lens: US11579410B2/table-3
- source: US11579410B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.988
- f_number: 2.56
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Camera lens assembly".
It has 3 elements and 6 aspheric surfaces. The focal length is 3.988 mm at f/2.56.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.38.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.0496 | 0.6767 | 1.511 / 64.17 | element 1, asphere |
| 2 | 2.0244 | 0.2902 | air | asphere |
| 3 | infinity | 0.03 | air | stop in the patent, stop |
| 4 | 1.8485 | 0.2495 | 1.528 / 55.78 | 3 in the patent, element 2, asphere |
| 5 | 1.7923 | 1.3024 | air | 4 in the patent, asphere |
| 6 | -1.6298 | 0.25 | 1.528 / 55.78 | 5 in the patent, element 3, asphere |
| 7 | -7.1273 | 0.1802 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.517 / 64.17 | 7 in the patent |
| 9 | infinity | 0.4 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.2415 | -1.4997E-02 | -1.94E-02 | 1.4354E-01 | -5.9301E-01 | 1.2546E+00 | -1.3337E+00 | 5.5769E-01 |
| 2 | 7.3756 | 1.408E-01 | -1.2529E-01 | 2.1054E+00 | -9.4535E+00 | 2.3099E+01 | -2.6522E+01 | 1.0825E+01 |
| 4 | 6.0584 | 3.6686E-01 | 1.0451E-01 | 4.4684E-01 | -3.1561E+00 | 1.2979E+01 | -2.0675E+01 | 1.0034E+01 |
| 5 | 7.9141 | 3.5986E-01 | 7.8044E-01 | -5.3606E+00 | 2.7148E+01 | -5.5201E+01 | 4.6383E+01 | -1.3849E+01 |
| 6 | -8.232 | -9.9174E-01 | 2.8964E+00 | -1.1036E+01 | 2.9201E+01 | -4.7668E+01 | 4.3402E+01 | -1.6145E+01 |
| 7 | -96.7887 | -7.4645E-01 | 1.9085E+00 | -4.8299E+00 | 8.0632E+00 | -8.089E+00 | 4.3698E+00 | -9.3204E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.988 | mm | 0.016 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.458 | mm | 0.0277 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 208.807 | mm | 1.67 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.064 | mm | 0.0325 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: object distance.
- Field: the plots of the patent are labelled up to this height.
