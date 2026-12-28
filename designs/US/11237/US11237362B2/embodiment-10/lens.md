# Wide-angle lens, 4 elements, 0.86 mm, f/2

- lens: US11237362B2/embodiment-10
- source: US11237362B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.86
- f_number: 2
- half_field_deg: 53.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 0.86 mm at f/2, with a half field of 53.6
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
- Half field: 53.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.605 | 0.236 | 1.572 / 57 | element 1, asphere |
| 2 | 1.116 | 0.186 | air | asphere |
| 3 | infinity | 0.075 | air | stop |
| 4 | 4.501 | 0.705 | 1.572 / 57 | element 2, asphere |
| 5 | 1.269 | -0.032 | air | asphere |
| 6 | infinity | 0.101 | air |  |
| 7 | 0.448 | 0.985 | 1.572 / 57 | element 3, asphere |
| 8 | -0.386 | -0.369 | air | asphere |
| 9 | infinity | 0.454 | air |  |
| 10 | -0.253 | 0.25 | 1.707 / 17.5 | element 4, asphere |
| 11 | -0.503 | 0.43 | air | asphere |
| 12 | infinity | 0.11 | 1.518 / 64.2 |  |
| 13 | infinity | 0.314 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -99 | 2.9955E+00 | -1.9646E+01 | 1.6062E+02 | -1.0906E+03 | 5.423E+03 | -1.8295E+04 | 3.9207E+04 |
| 2 | 6.0087 | 4.9655E+00 | 3.0586E+01 | -1.4567E+03 | 2.5579E+04 | -1.1938E+05 | -1.7116E+06 | 2.4912E+07 |
| 4 | 38.174 | 5.9208E-01 | 1.278E+01 | -4.2587E+02 | 1.0587E+04 | -1.5943E+05 | 1.4286E+06 | -7.522E+06 |
| 5 | -0.23625 | -9.5693E+00 | 1.1031E+02 | -1.1215E+03 | 8.2828E+03 | -4.2019E+04 | 1.4208E+05 | -3.0486E+05 |
| 7 | -6.7603 | -3.0496E-01 | 2.7104E+00 | -2.0084E+01 | 6.6826E+01 | -5.0776E+01 | -3.1044E+02 | 9.85E+02 |
| 8 | -5.6258 | -3.3853E+00 | 4.5137E+01 | -3.7283E+02 | 1.8404E+03 | -5.6308E+03 | 1.0822E+04 | -1.2757E+04 |
| 10 | -2.4997 | -6.1615E-01 | 1.8124E+01 | -1.8449E+02 | 1.0295E+03 | -3.3771E+03 | 6.6921E+03 | -7.9069E+03 |
| 11 | -1.2558 | 2.084E+00 | -3.6037E+00 | -5.9603E+00 | 9.481E+01 | -3.6854E+02 | 7.2963E+02 | -8.0531E+02 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -4.7754E+04 | 2.4955E+04 |
| 2 | -9.4473E+07 | 3.3966E+07 |
| 4 | 2.1594E+07 | -2.6246E+07 |
| 5 | 3.7472E+05 | -2.0037E+05 |
| 7 | -1.15E+03 | 4.9203E+02 |
| 8 | 8.4524E+03 | -2.414E+03 |
| 10 | 5.1502E+03 | -1.4287E+03 |
| 11 | 4.7367E+02 | -1.1621E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.86 | mm | 0.006 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.34 | mm | 0.0107 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.36 | mm | 0.0269 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.64 | mm | 0.006 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.22 | mm | 0.00976 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
