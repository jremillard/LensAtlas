# Miniature camera lens, 9 elements, 7.65 mm, f/1.6

- lens: US11994655B2/embodiment-3
- source: US11994655B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.65
- f_number: 1.6
- half_field_deg: 38.75
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical
lens". It has 9 elements and 18 aspheric surfaces. The focal length is 7.65 mm at f/1.6, with a half
field of 38.75 degrees.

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
- Half field: 38.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.935 | air | stop in the patent, stop |
| 2 | 3.411 | 0.731 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 3.649 | 0.179 | air | 2 in the patent, asphere |
| 4 | 3.468 | 0.67 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 12.119 | 0.446 | air | 4 in the patent, asphere |
| 6 | 13.764 | 0.3 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | 6.69 | 0.632 | air | 6 in the patent, asphere |
| 8 | -16.895 | 0.602 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -6.662 | 0.04 | air | 8 in the patent, asphere |
| 10 | -31.377 | 0.833 | 1.5661 / 37.71 | 9 in the patent, element 5, asphere |
| 11 | -7.743 | 0.08 | air | 10 in the patent, asphere |
| 12 | -5.274 | 0.4 | 1.661 / 20.53 | 11 in the patent, element 6, asphere |
| 13 | -11.982 | 0.657 | air | 12 in the patent, asphere |
| 14 | -23.28 | 0.735 | 1.5444 / 55.82 | 13 in the patent, element 7, asphere |
| 15 | -6.2 | 0.05 | air | 14 in the patent, asphere |
| 16 | 15.346 | 1.165 | 1.5661 / 37.71 | 15 in the patent, element 8, asphere |
| 17 | -156.759 | 1.005 | air | 16 in the patent, asphere |
| 18 | -4.471 | 0.5 | 1.5346 / 55.69 | 17 in the patent, element 9, asphere |
| 19 | 8.705 | 0.6 | air | 18 in the patent, asphere |
| 20 | infinity | 0.21 | 1.5168 / 64.17 | 19 in the patent |
| 21 | infinity | 0.244 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1865 | 2.4441E-03 | 3.7455E-05 | 1.3668E-04 | -2.9226E-05 | 3.7448E-06 | -2.2717E-07 | 1.3816E-08 |
| 3 | -6.6955 | 3.4762E-03 | -3.185E-03 | 1.0776E-03 | -2.29E-04 | 3.3392E-05 | -2.7858E-06 | 1.0424E-07 |
| 4 | -5.4402 | 3.9795E-03 | -3.1774E-03 | 5.7757E-04 | -7.2364E-05 | 1.1775E-05 | -1.5551E-06 | 9.1913E-08 |
| 5 | -16.277 | -2.5852E-04 | -9.5588E-04 | -5.8383E-05 | 1.1892E-04 | -3.6533E-05 | 5.0543E-06 | -2.691E-07 |
| 6 | -47.978 | -3.9363E-03 | -6.0125E-04 | 7.3687E-04 | -2.3879E-04 | 2.1592E-05 | 2.4339E-06 | -4.0939E-07 |
| 7 | -0.49466 | -1.97E-03 | -3.9772E-04 | 9.1447E-04 | -3.4036E-04 | 5.4859E-05 | -2.1234E-06 | -1.2627E-07 |
| 8 | 24.247 | -9.1636E-04 | -4.0042E-04 | -3.2785E-04 | 1.3234E-04 | 1.267E-05 | -7.4168E-06 | 6.1659E-07 |
| 9 | -2.6726 | 1.3497E-02 | -1.3179E-02 | 5.6952E-03 | -1.593E-03 | 3.1295E-04 | -3.5174E-05 | 1.5785E-06 |
| 10 | 62.555 | 9.8501E-03 | -1.1959E-02 | 5.2721E-03 | -1.3746E-03 | 2.1635E-04 | -1.8361E-05 | 6.27E-07 |
| 11 | 3.8959 | 6.6977E-04 | -1.6149E-03 | 6.5889E-04 | -2.0748E-04 | 3.0785E-05 | -1.8854E-06 | 3.2723E-08 |
| 12 | -5.6877 | 4.9053E-03 | -1.4223E-03 | -2.1594E-04 | 1.2406E-04 | -1.5179E-05 | 4.4844E-07 | 1.3404E-08 |
| 13 | 3.3874 | 1.7132E-03 | 4.7358E-04 | -9.7207E-04 | 3.145E-04 | -4.3375E-05 | 2.7906E-06 | -6.8682E-08 |
| 14 | 22.241 | -1.5803E-03 | 1.0838E-03 | -5.0298E-04 | 9.3506E-05 | -8.4685E-06 | 3.6189E-07 | -5.7049E-09 |
| 15 | -4.8022 | 1.1165E-03 | -3.5909E-04 | 1.2822E-04 | -1.9832E-05 | 1.7014E-06 | -7.6965E-08 | 1.3837E-09 |
| 16 | -85.877 | -7.2798E-04 | -4.328E-04 | 5.4343E-05 | -5.8625E-06 | 4.6889E-07 | -1.8442E-08 | 2.6491E-10 |
| 17 | -30.85 | -1.7188E-03 | 7.8941E-04 | -2.1372E-04 | 2.3795E-05 | -1.3957E-06 | 4.2344E-08 | -5.1783E-10 |
| 18 | -1.0318 | -6.5311E-04 | 2.16E-04 | -2.4566E-05 | 2.3655E-06 | -1.223E-07 | 3.2761E-09 | -3.6372E-11 |
| 19 | -8.8736 | -2.0372E-03 | -2.0351E-04 | 3.6803E-05 | -2.4254E-06 | 8.2084E-08 | -1.4426E-09 | 1.0418E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.65 | mm | 0.0306 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 45.902 | mm | 0.367 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.658 | mm | 0.0693 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -19.858 | mm | 0.159 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 19.731 | mm | 0.158 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 17.845 | mm | 0.143 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -14.473 | mm | 0.116 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 15.241 | mm | 0.122 | printed | TABLE-US-00009 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 24.634 | mm | 0.197 | printed | TABLE-US-00009 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -5.435 | mm | 0.0435 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.75 deg | 6 | mm | 0.12 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element3` (calculated -20.0307), `f_element6` (calculated -14.5984):
  patent's focal lengths fit a wavelength near 546-555 nm, table prints nd.
