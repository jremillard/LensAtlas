# Camera lens, 7 elements, 5 mm

- lens: US9507127B2/example-8
- source: US9507127B2
- example: Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- f_number: 1.5
- half_field_deg: 34.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 4 aspheric surfaces. The focal length is 5 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.6205 | 0.8 | 1.7725 / 49.6 | element 1 |
| 2 | 3.48 | 1.8847 | air |  |
| 3 | 43.5111 | 2.5 | 1.9229 / 20.9 | element 2, asphere |
| 4 | -14.9446 | 0.2999 | air | asphere |
| 5 | 13.5452 | 3.4985 | 1.618 / 63.3 | element 3 |
| 6 | -5.3399 | 0.2 | air |  |
| 7 | infinity | 0.6999 | air | stop |
| 8 | -34.4208 | 0.8001 | 1.9229 / 18.9 | element 4 |
| 9 | 6.5967 | 0.8 | air |  |
| 10 | 107.1736 | 2.4033 | 1.8061 / 40.9 | element 5, asphere |
| 11 | -9.1985 | 0.1072 | air | asphere |
| 12 | 6.1084 | 3.0002 | 1.618 / 63.3 | element 6 |
| 13 | -21.7654 | 0.8502 | air |  |
| 14 | -7.072 | 0.8502 | 1.6009 / 41.4 | element 7 |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 1.86174 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.5242656E-03 | -1.0323877E-03 | 3.2907309E-04 | 8.8852663E-05 | 2.7655784E-06 | -4.5098642E-06 | -1.072553E-06 |
| 4 | 0 | 4.7997895E-05 | 8.8354584E-04 | 7.3719851E-05 | 4.1638268E-05 | 1.1831154E-05 | 9.0017482E-07 | -5.9575796E-07 |
| 10 | 0 | -1.1988165E-03 | 4.2757601E-04 | 3.4279676E-04 | -1.0844808E-04 | -5.057648E-05 | -7.0384156E-07 | 6.1033321E-06 |
| 11 | 0 | 5.4218772E-06 | -1.1359882E-04 | -1.2913814E-04 | 2.6333776E-05 | 8.1017686E-06 | -2.3128659E-06 | -1.8265052E-06 |

| surface | A10 | A11 |
|---|---|---|
| 3 | 2.0841163E-07 | 1.3587618E-07 |
| 4 | -9.5954288E-08 | 2.0347678E-07 |
| 10 | 6.9684092E-07 | -6.4881703E-07 |
| 11 | -4.3161481E-07 | 1.6922208E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
