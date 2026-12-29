# Camera lens, 7 elements, 4.76 mm

- lens: US9507127B2/example-17
- source: US9507127B2
- example: Example 17, TABLE-US-00017 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.76
- f_number: 1.5
- half_field_deg: 34.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 7 aspheric surfaces. The focal length is 4.76 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.0007 | 1.0546 | 1.5891 / 61.1 | element 1 |
| 2 | 3.9005 | 2.5843 | air |  |
| 3 | -15.0634 | 3.4999 | 1.9037 / 31.3 | element 2 |
| 4 | -8.7725 | 0.3 | air |  |
| 5 | 17.2957 | 2.7 | 1.5316 / 55.5 | element 3, asphere |
| 6 | -11.8924 | 0.2 | air | asphere |
| 7 | infinity | 0.7498 | air | stop |
| 8 | -5.0235 | 1 | 1.6335 / 23.6 | element 4, asphere |
| 9 | -16.8231 | 0.59 | air | asphere |
| 10 | -267.0415 | 2.9925 | 1.5316 / 55.5 | element 5, asphere |
| 11 | -8.1372 | 0.1072 | air | asphere |
| 12 | 6.5086 | 3.75 | 1.5891 / 61.1 | element 6 |
| 13 | -8.0207 | 0.9221 | air |  |
| 14 | -5.5998 | 0.8502 | 1.6335 / 23.6 | element 7, asphere |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.68161 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0.0173158 | -7.7815906E-04 | 3.3528541E-06 | -3.7284573E-06 | -4.7668574E-08 | 2.1446197E-09 | 1.4207732E-09 | 7.3117295E-10 |
| 6 | 0.2266417 | -1.3664459E-04 | -1.015289E-04 | -6.95661E-08 | 4.516524E-07 | 9.7363078E-08 | 9.1861669E-09 | -1.6573302E-09 |
| 8 | -2.1334246 | 6.9612534E-03 | -3.6910213E-04 | 9.4549523E-06 | 1.3840763E-06 | 9.6156655E-08 | -2.2341728E-08 | -1.0712261E-09 |
| 9 | -1 | 8.5746123E-03 | 2.301445E-04 | 1.4986405E-06 | 2.9270849E-07 | -2.8393121E-08 | -9.1585147E-09 | 2.4187792E-10 |
| 10 | 0 | 1.8854236E-03 | 3.293568E-04 | -1.6818575E-05 | -4.879935E-07 | -2.5404792E-08 | 8.9026158E-10 | -4.4499197E-11 |
| 11 | -1.23343205 | -6.1902814E-04 | -5.8954493E-05 | -7.5472047E-07 | 6.2055094E-09 | -2.4272251E-09 | -9.5535688E-10 | -4.5057366E-11 |
| 14 | -2.188074 | -4.1569538E-03 | -5.3601859E-05 | -2.100925E-06 | -4.8914875E-07 | 5.7117921E-08 | 2.1857391E-08 | -2.5727061E-09 |

| surface | A10 | A11 |
|---|---|---|
| 5 | -4.9543863E-11 | -6.5135012E-13 |
| 6 | -7.8632128E-11 | 9.3857461E-12 |
| 8 | 4.7216424E-10 | -4.2953847E-11 |
| 9 | -1.6925774E-11 | -8.1139623E-12 |
| 10 | 7.6347764E-11 | -2.2926178E-12 |
| 11 | -1.8450392E-12 | 1.2968772E-12 |
| 14 | 8.5982306E-11 | -6.1070801E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.76 | mm | 0.019 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
