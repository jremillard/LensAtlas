# Miniature camera lens, 5 elements, 3.02 mm, f/2.3

- lens: US8717688B2/embodiment-2
- source: US8717688B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.02
- f_number: 2.3
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.02 mm at f/2.3, with a half field
of 36.8 degrees.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.124 | air | stop |
| 2 | 1.341 | 0.511 | 1.544 / 55.9 | element 1, asphere |
| 3 | -33.327 | 0.164 | air | asphere |
| 4 | -1.662 | 0.303 | 1.64 / 23.3 | element 2, asphere |
| 5 | -11.44 | 0.136 | air | asphere |
| 6 | 1.777 | 0.336 | 1.544 / 55.9 | element 3, asphere |
| 7 | 17.228 | 0.395 | air | asphere |
| 8 | -1.052 | 0.324 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.347 | 0.221 | air | asphere |
| 10 | 1.421 | 0.605 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.031 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.256 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.2985 | 2.3562E-02 | 1.7782E-01 | -1.2287E+00 | 2.9289E+00 | -4.0865E+00 | 1.3267E+00 |
| 3 | -1 | -1.272E-01 | -2.6463E-01 | 2.7408E-01 | -1.4207E+00 | 2.2039E+00 | -1.1188E+00 |
| 4 | -2.291 | 6.109E-02 | 7.9998E-02 | -7.1756E-01 | 9.3992E-01 | 7.3491E-01 | -7.7107E-01 |
| 5 | 20 | -3.9019E-02 | 5.6343E-01 | -8.3748E-01 | -6.8154E-02 | 1.7674E+00 | -1.2359E+00 |
| 6 | -8.4154 | -2.0099E-01 | 4.3412E-01 | -1.7009E+00 | 4.0855E+00 | -7.1344E+00 | 4.1877E+00 |
| 7 | 19.918 | -8.0892E-02 | -3.6222E-01 | 1.1821E+00 | -1.8945E+00 | 9.6277E-01 | 4.4738E-02 |
| 8 | -1.4139 | 7.1487E-03 | -4.1699E-01 | 5.2475E-01 | 9.5544E-01 | -1.4931E+00 | 5.0161E-01 |
| 9 | -2.4979 | -2.9799E-01 | 5.5441E-01 | -9.7952E-01 | 1.3886E+00 | -9.0408E-01 | 2.049E-01 |
| 10 | -13.4 | -1.7791E-01 | 1.5728E-03 | 9.1437E-02 | -8.8952E-02 | 3.4909E-02 | -4.7073E-03 |
| 11 | -4.3969 | -1.6704E-01 | 1.3155E-01 | -8.3474E-02 | 3.2133E-02 | -7.1609E-03 | 6.8408E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.02 | mm | 0.0121 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.38 | mm | 0.019 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.08 | mm | 0.0246 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.61 | mm | 0.0289 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.34 | mm | 0.115 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.26 | mm | 0.122 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
