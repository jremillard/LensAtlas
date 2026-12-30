# Miniature camera lens, 4 elements, 1.4 mm

- lens: US11656430B2/table-3
- source: US11656430B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.4 mm at f/3.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 4 from surface 1.
- Stop: surface 5.
- Numerical aperture at the object 0.22.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3530 | 1.0208 | 1.546 / 56.11 | element 1, asphere |
| 2 | -2.4091 | 0.03 | air | asphere |
| 3 | -3.8514 | 0.2385 | 1.678 / 19.25 | element 2, asphere |
| 4 | 7.8264 | 0.0639 | air | asphere |
| 5 | infinity | 1.0669 | air | stop |
| 6 | 2.9507 | 0.6382 | 1.678 / 19.25 | element 3, asphere |
| 7 | 6.4371 | 1.4937 | air | asphere |
| 8 | 2.0811 | 0.2454 | 1.536 / 55.74 | element 4, asphere |
| 9 | 0.7897 | 0.6152 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.17 | filter or cover glass |
| 11 | infinity | 0.7775 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0337 | -2.5603E-02 | 3.108E-02 | -2.3901E-01 | 8.8799E-01 | -2.0166E+00 | 2.7517E+00 | -2.2038E+00 | 9.4326E-01 | -1.6614E-01 |
| 2 | -5.2058 | -1.094E+00 | 6.8572E+00 | -2.3252E+01 | 4.9988E+01 | -6.9946E+01 | 6.3066E+01 | -3.5193E+01 | 1.1029E+01 | -1.4815E+00 |
| 3 | 10.4476 | -1.1273E+00 | 6.8492E+00 | -2.1137E+01 | 3.8569E+01 | -3.7996E+01 | 1.0736E+01 | 1.4854E+01 | -1.465E+01 | 3.9433E+00 |
| 4 | 79.2166 | -2.0858E-01 | 9.2688E-01 | -3.2332E-01 | -7.4887E+00 | 2.5221E+01 | -3.3656E+01 | 1.1301E+01 | 1.519E+01 | -1.1418E+01 |
| 6 | -99 | 4.3809E-01 | -1.8496E+00 | 6.9877E+00 | -1.9805E+01 | 3.8735E+01 | -5.019E+01 | 4.0665E+01 | -1.8522E+01 | 3.599E+00 |
| 7 | -97.5021 | 2.854E-02 | 6.5985E-02 | -5.508E-01 | 1.803E+00 | -3.9941E+00 | 5.5409E+00 | -4.7061E+00 | 2.2369E+00 | -4.4939E-01 |
| 8 | -33.1741 | -1.0598E+00 | 1.27E+00 | -3.6803E+00 | 1.4476E+01 | -3.9187E+01 | 6.3369E+01 | -5.962E+01 | 2.9935E+01 | -6.1464E+00 |
| 9 | -5.4585 | -6.8035E-01 | 8.5177E-01 | -6.5423E-01 | 1.1324E-02 | 5.2873E-01 | -5.513E-01 | 2.7641E-01 | -7.2276E-02 | 8.1061E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.4 | mm | 0.00955 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10.
- The printed F-number 3.9 is that of the light at the image, for the near object. The focal length
  divided by the entrance pupil diameter is 0.58 in the patent, and N sin(theta) at the object is
  0.22.
