# Camera lens, 7 elements, 4.82 mm

- lens: US9507127B2/example-24
- source: US9507127B2
- example: Example 24, TABLE-US-00024 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.82
- f_number: 1.5
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 7 aspheric surfaces. The focal length is 4.82 mm.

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
- Half field: 34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.1852 | 0.9 | 1.7725 / 49.6 | element 1 |
| 2 | 5.2118 | 2.2 | air |  |
| 3 | 181.7894 | 3.3001 | 1.9037 / 31.3 | element 2 |
| 4 | -13.3226 | 0.2497 | air |  |
| 5 | 19.1714 | 3.5893 | 1.5316 / 55.5 | element 3, asphere |
| 6 | -28.7537 | 0.2 | air | asphere |
| 7 | infinity | 0.6999 | air | stop |
| 8 | -7.2635 | 0.8 | 1.6335 / 23.6 | element 4, asphere |
| 9 | 17.258 | 0.6 | air | asphere |
| 10 | 272.1485 | 2.8007 | 1.5316 / 55.5 | element 5, asphere |
| 11 | -4.7814 | 0.1072 | air | asphere |
| 12 | 5.9164 | 3.75 | 1.618 / 63.3 | element 6 |
| 13 | -9.044 | 0.88 | air |  |
| 14 | -4.8863 | 0.8502 | 1.6335 / 23.6 | element 7, asphere |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.12778 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 2.023193E-03 | -2.1532615E-03 | 1.3362853E-03 | -2.3983309E-04 | -1.2269021E-05 | 7.9043439E-06 | 0 |
| 6 | 0 | 9.0151806E-04 | 2.2648824E-03 | -6.2436147E-04 | -1.5955139E-04 | 1.6731799E-04 | -6.7753242E-05 | 0 |
| 8 | 0 | -2.2816842E-03 | 1.5196477E-03 | -1.4255095E-03 | -4.7290709E-04 | -2.5383382E-04 | 2.5844351E-04 | -6.7334214E-05 |
| 9 | 0 | 3.4645355E-03 | -5.6610633E-03 | 2.2130224E-03 | -9.4394187E-05 | 2.9922472E-05 | -2.111833E-05 | 0 |
| 10 | 0 | 8.2963625E-05 | 3.5717666E-03 | -3.3650791E-03 | 9.252921E-04 | 9.5691356E-04 | -3.7697523E-04 | -5.924132E-05 |
| 11 | 0 | -4.2897828E-04 | -1.9406923E-03 | 2.2374942E-03 | -1.5260704E-04 | -6.0961067E-04 | 1.8824154E-04 | 5.9566907E-05 |
| 14 | -4.7420961 | -3.1161439E-03 | -2.963754E-03 | -8.9822457E-04 | 2.5896394E-04 | 0 | 0 | 0 |

| surface | A10 | A11 |
|---|---|---|
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 4.1942641E-05 | -4.7624463E-06 |
| 11 | -3.5757891E-05 | 4.6000623E-06 |
| 14 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.82 | mm | 0.0193 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
