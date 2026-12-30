# Miniature camera lens, 4 elements, 1.41 mm

- lens: US11656430B2/table-1
- source: US11656430B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.41 mm at f/3.57.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 4 from surface 1.
- Stop: surface 5.
- Numerical aperture at the object 0.24.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3616 | 1.0364 | 1.546 / 56.11 | element 1, asphere |
| 2 | -2.3835 | 0.0363 | air | asphere |
| 3 | -3.8733 | 0.2385 | 1.678 / 19.25 | element 2, asphere |
| 4 | 7.9274 | 0.0917 | air | asphere |
| 5 | infinity | 1.1403 | air | stop |
| 6 | 2.9102 | 0.5148 | 1.678 / 19.25 | element 3, asphere |
| 7 | 6.4636 | 1.517 | air | asphere |
| 8 | 2.0325 | 0.2385 | 1.536 / 55.74 | element 4, asphere |
| 9 | 0.7770 | 0.6152 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.17 | filter or cover glass |
| 11 | infinity | 0.7813 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0371 | -3.3155E-02 | 1.0783E-01 | -7.7128E-01 | 2.7552E+00 | -5.7183E+00 | 7.0631E+00 | -5.1293E+00 | 2.0207E+00 | -3.3399E-01 |
| 2 | -4.6364 | -9.5211E-01 | 4.6407E+00 | -1.0786E+01 | 1.2474E+01 | -3.0152E+00 | -9.6926E+00 | 1.2104E+01 | -5.8731E+00 | 1.0733E+00 |
| 3 | 9.5261 | -1.0118E+00 | 4.672E+00 | -7.7344E+00 | -4.176E+00 | 4.0346E+01 | -7.3349E+01 | 6.57E+01 | -2.9963E+01 | 5.5448E+00 |
| 4 | 77.141 | -2.1324E-01 | 9.789E-01 | -1.4979E+00 | 4.0577E+00 | -2.6034E+01 | 8.6376E+01 | -1.428E+02 | 1.173E+02 | -3.8501E+01 |
| 6 | -99 | 4.6989E-01 | -1.8231E+00 | 6.5626E+00 | -1.7914E+01 | 3.4072E+01 | -4.3455E+01 | 3.5004E+01 | -1.6022E+01 | 3.1663E+00 |
| 7 | -62.9269 | 3.0369E-02 | 2.2725E-01 | -1.4403E+00 | 4.9501E+00 | -1.124E+01 | 1.6058E+01 | -1.4072E+01 | 6.8823E+00 | -1.4208E+00 |
| 8 | -29.8955 | -1.1166E+00 | 1.6811E+00 | -5.1718E+00 | 1.8842E+01 | -4.7831E+01 | 7.3937E+01 | -6.6956E+01 | 3.2401E+01 | -6.4139E+00 |
| 9 | -5.4945 | -6.7653E-01 | 8.8267E-01 | -6.7812E-01 | -4.7351E-02 | 7.0006E-01 | -7.6214E-01 | 4.2098E-01 | -1.2607E-01 | 1.6561E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.41 | mm | 0.0081 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10.
- The printed F-number 3.57 is that of the light at the image, for the near object. The focal length
  divided by the entrance pupil diameter is 0.52 in the patent, and N sin(theta) at the object is
  0.24.
