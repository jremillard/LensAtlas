# Wide-angle lens, 4 elements, 1.23 mm, f/2.45

- lens: US8988796B1/embodiment-2
- source: US8988796B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.23
- f_number: 2.45
- half_field_deg: 45.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system,
imaging device and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
1.23 mm at f/2.45, with a half field of 45.6 degrees.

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
- Half field: 45.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.728 | 0.217 | 1.64 / 22 | element 1, asphere |
| 2 | 1.647 | 0.041 | air | asphere |
| 3 | infinity | 0.02 | air | stop |
| 4 | 2.201 | 0.685 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.465 | 0.138 | air | asphere |
| 6 | -0.213 | 0.222 | 1.634 / 23.8 | element 3, asphere |
| 7 | -0.479 | 0.03 | air | asphere |
| 8 | 0.691 | 0.43 | 1.535 / 55.7 | element 4, asphere |
| 9 | 7.112 | 0.3 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.171 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.78611 | 2.7433E-01 | -1.5466E+00 | 4.7455E+01 | -6.0092E+02 | 4.0961E+03 | -1.4631E+04 | 2.0715E+04 |
| 2 | 22.256 | 3.5449E-01 | -2.9377E+01 | 6.4129E+02 | -3.8207E+03 | -1.6432E+05 | 3.1882E+06 | -1.7563E+07 |
| 4 | 44.287 | -1.1581E+00 | 8.9406E-01 | 4.187E+01 | -7.318E+03 | 1.329E+05 | -1.1481E+06 | 3.7732E+06 |
| 5 | -0.68249 | -5.9944E-01 | 3.6061E-01 | 1.6896E+01 | -3.8194E+02 | 3.0043E+03 | -1.068E+04 | 1.3826E+04 |
| 6 | -1.0107 | 3.8803E+00 | -4.286E+00 | -1.1314E+02 | 1.5859E+03 | -8.7686E+03 | 2.3054E+04 | -2.3557E+04 |
| 7 | -3.0532 | -1.7079E+00 | 8.7245E+00 | -3.7291E+01 | 1.7181E+02 | -4.8143E+02 | 6.7878E+02 | -3.6776E+02 |
| 8 | -0.74231 | -1.1152E+00 | 2.9613E+00 | -9.2058E+00 | 1.7048E+01 | -1.9563E+01 | 1.311E+01 | -4.1607E+00 |
| 9 | 22.155 | 1.6267E+00 | -4.5228E+00 | 6.463E+00 | -5.873E+00 | 3.4083E+00 | -1.192E+00 | 1.9105E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.23 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1207.16 | mm | 9.66 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.78 | mm | 0.00624 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -0.9 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
