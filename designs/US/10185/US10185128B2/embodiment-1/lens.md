# Miniature camera lens, 5 elements, 3.12 mm, f/2.12

- lens: US10185128B2/embodiment-1
- source: US10185128B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.12
- f_number: 2.12
- half_field_deg: 43.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical photographing lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 3.12 mm at f/2.12, with a half field of 43.2 degrees.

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
- Half field: 43.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.174 | air | stop |
| 2 | 1.278 | 0.436 | 1.545 / 56 | element 1, asphere |
| 3 | 4.428 | 0.035 | air | asphere |
| 4 | 8.614 | 0.21 | 1.614 / 26 | element 2, asphere |
| 5 | 4.249 | 0.333 | air | asphere |
| 6 | 5.963 | 0.21 | 1.66 / 20.4 | element 3, asphere |
| 7 | 3.257 | 0.226 | air | asphere |
| 8 | -3.156 | 0.885 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.51 | 0.03 | air | asphere |
| 10 | 11.182 | 0.3 | 1.534 / 55.9 | element 5, asphere |
| 11 | 0.526 | 0.393 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.847 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.1696 | 1.936E-01 | 1.5523E-01 | -2.0016E+00 | 6.0478E+00 | -9.9174E+00 | 5.6697E+00 | 0 |
| 3 | 9.6813 | -5.3045E-01 | 4.3082E-01 | 1.8884E+00 | -8.1201E+00 | 1.0516E+01 | -4.6121E+00 | 0 |
| 4 | 90 | -4.6698E-01 | 1.2737E+00 | 6.719E-01 | -7.1892E+00 | 1.1653E+01 | -5.7164E+00 | 0 |
| 5 | 30.627 | -1.0633E-01 | 9.3187E-01 | -5.4389E-01 | -2.9346E+00 | 7.4853E+00 | -5.6828E+00 | 0 |
| 6 | -42.381 | -4.5346E-01 | -1.6601E-01 | 3.0342E+00 | -1.2073E+01 | 2.0472E+01 | -1.3595E+01 | 0 |
| 7 | -22.054 | -3.3977E-01 | 8.1286E-02 | 8.0307E-01 | -2.6251E+00 | 3.9398E+00 | -2.8473E+00 | 7.8311E-01 |
| 8 | -31.417 | -2.987E-01 | 4.9234E-01 | -1.7928E+00 | 3.6154E+00 | -3.3049E+00 | 1.4109E+00 | -2.3405E-01 |
| 9 | -4.1832 | -4.0313E-01 | 2.6818E-01 | 2.3022E-01 | -1.0337E+00 | 1.1615E+00 | -5.2811E-01 | 8.5364E-02 |
| 10 | -99 | -2.1101E-01 | 8.7462E-02 | -2.1715E-03 | -7.2003E-03 | 2.1446E-03 | -2.6151E-04 | 1.2022E-05 |
| 11 | -6.5158 | -1.674E-01 | 1.0539E-01 | -5.1424E-02 | 1.6135E-02 | -3.0016E-03 | 3.0272E-04 | -1.2793E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.12 | mm | 0.0125 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.14 | mm | 0.0251 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.91 | mm | 0.111 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.22 | mm | 0.0898 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.04 | mm | 0.00832 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
