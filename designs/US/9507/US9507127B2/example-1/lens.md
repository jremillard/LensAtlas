# Camera lens, 7 elements, 4.89 mm

- lens: US9507127B2/example-1
- source: US9507127B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.89
- f_number: 1.5
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 3 aspheric surfaces. The focal length is 4.89 mm.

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
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.5983 | 0.9 | 1.755 / 52.3 | element 1 |
| 2 | 3.9407 | 2.2 | air |  |
| 3 | 1418.189 | 2.7 | 1.6889 / 31.1 | element 2, asphere |
| 4 | -8.6283 | 0.2674 | air |  |
| 5 | 35.517 | 3.45 | 1.618 / 63.3 | element 3 |
| 6 | -6.5413 | 0.2 | air |  |
| 7 | infinity | 0.7499 | air | stop |
| 8 | -7.7661 | 0.8527 | 1.8081 / 22.8 | element 4 |
| 9 | 13.1836 | 0.6 | air |  |
| 10 | -128.298 | 3 | 1.6935 / 53.2 | element 5, asphere |
| 11 | -6.2299 | 0.1072 | air | asphere |
| 12 | 7.9583 | 3.5 | 1.618 / 63.3 | element 6 |
| 13 | -7.2032 | 0.9972 | air |  |
| 14 | -5.3495 | 0.8502 | 1.6989 / 30.1 | element 7 |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.74583 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 9.4054568E-04 | -9.6514452E-04 | 2.8120323E-04 | -4.8998712E-04 | 1.1874261E-04 | 9.9267336E-05 | -5.170625E-05 |
| 10 | 0 | 7.995913E-04 | -8.3031227E-04 | 3.7856728E-05 | -5.9007147E-04 | 5.4237086E-04 | -1.986196E-04 | 1.3536992E-05 |
| 11 | 0 | 5.3789577E-03 | -8.8065545E-03 | 5.8275261E-03 | -8.9014027E-04 | -7.0952284E-04 | 2.2388477E-04 | 6.3404446E-05 |

| surface | A10 | A11 |
|---|---|---|
| 3 | 6.6665663E-06 | 0 |
| 10 | 4.2587338E-06 | -4.5704597E-07 |
| 11 | -3.6597826E-05 | 4.4253374E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.89 | mm | 0.0196 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
