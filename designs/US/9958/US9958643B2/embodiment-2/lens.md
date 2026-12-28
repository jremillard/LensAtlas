# Miniature camera lens, 4 elements, 1.323 mm, f/1.8

- lens: US9958643B2/embodiment-2
- source: US9958643B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.323
- f_number: 1.8
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.323 mm at
f/1.8, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.815155869 | 0.175 | 1.515 / 56.55 | element 1, asphere |
| 2 | 1.16843349 | 0.051 | air | asphere |
| 3 | infinity | 0.066 | air | stop |
| 4 | 0.599339272 | 0.45 | 1.544 / 55.96 | element 2, asphere |
| 5 | -1.411016917 | 0.133 | air | asphere |
| 6 | -0.317760089 | 0.187 | 1.642 / 22.46 | element 3, asphere |
| 7 | -0.356324528 | 0.05 | air | asphere |
| 8 | 1.400960481 | 0.238 | 1.642 / 22.46 | element 4, asphere |
| 9 | 0.686143826 | 0.219 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.13 |  |
| 11 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -21.00896 | -1.034815E+00 | -1.467293E+01 | 4.84622E+02 | -7.102825E+03 | 5.884002E+04 | -2.820526E+05 | 7.245452E+05 |
| 2 | -31.1765 | -1.247743E+00 | -3.933644E+01 | 1.049222E+03 | -1.234792E+04 | 5.356074E+04 | 1.558329E+05 | -2.134561E+06 |
| 4 | -0.6594072 | -2.144582E+00 | -2.397809E+01 | 1.46654E+03 | -4.393327E+04 | 7.002153E+05 | -6.248007E+06 | 2.912419E+07 |
| 5 | -5.74934 | -5.564182E-01 | -5.601046E+01 | 7.715029E+02 | -8.580555E+03 | 6.735915E+04 | -2.902619E+05 | 5.267012E+05 |
| 6 | -1.293538 | 5.280891E+00 | -4.929357E+01 | -5.52467E+02 | 2.181848E+04 | -2.298819E+05 | 1.176507E+06 | -3.006163E+06 |
| 7 | -1.778968 | 7.147752E+00 | -1.152802E+02 | 1.188148E+03 | -6.205622E+03 | 2.212051E+04 | -6.949962E+04 | 1.681686E+05 |
| 8 | -0.09958872 | 2.668792E+00 | -1.053723E+02 | 1.164018E+03 | -7.629138E+03 | 3.098893E+04 | -7.777603E+04 | 1.168351E+05 |
| 9 | -9.720777 | -6.993487E-01 | -9.822777E+00 | 9.374187E+01 | -4.377047E+02 | 1.160682E+03 | -1.720966E+03 | 1.259258E+03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -7.701193E+05 | 1.874256E+01 |
| 2 | 5.176547E+06 | 0 |
| 4 | -5.535295E+07 | 0 |
| 5 | -1.326747E+05 | 0 |
| 6 | 3.050941E+06 | 0 |
| 7 | -1.9066E+05 | 0 |
| 8 | -9.146103E+04 | 0 |
| 9 | -3.228384E+02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.323 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.014 | mm | 0.0321 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.837 | mm | 0.0067 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.004 | mm | 0.04 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.39 | mm | 0.0191 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 5.10459): patent's element focal length is at the 555
  nm reference; the printed index 1.642 is the d-line value.
