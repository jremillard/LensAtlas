# Camera lens, 7 elements, 4.82 mm

- lens: US9507127B2/example-3
- source: US9507127B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.82
- f_number: 1.5
- half_field_deg: 35.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 3 aspheric surfaces. The focal length is 4.82 mm.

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
- Half field: 35.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.4885 | 0.9 | 1.7725 / 49.6 | element 1 |
| 2 | 4.215 | 2.2 | air |  |
| 3 | 57.7016 | 3.0624 | 1.6889 / 31.1 | element 2, asphere |
| 4 | -10.9634 | 0.3001 | air |  |
| 5 | 36.949 | 3.4767 | 1.618 / 63.3 | element 3 |
| 6 | -7.1861 | 0.2 | air |  |
| 7 | infinity | 0.7499 | air | stop |
| 8 | -10.0009 | 1 | 1.8052 / 25.4 | element 4 |
| 9 | 12.9243 | 0.6 | air |  |
| 10 | -422.9977 | 3.0001 | 1.6935 / 53.2 | element 5, asphere |
| 11 | -5.9633 | 0.1072 | air | asphere |
| 12 | 7.0131 | 3.5 | 1.618 / 63.3 | element 6 |
| 13 | -7.4273 | 0.88 | air |  |
| 14 | -5.7143 | 0.9001 | 1.7847 / 26.3 | element 7 |
| 15 | 20 | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.098 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 3.9174131E-03 | -3.6453651E-03 | 1.3998443E-03 | -5.8434217E-04 | 7.0852888E-05 | 9.9541709E-05 | -4.7335262E-05 |
| 10 | 0 | -9.1930626E-04 | 2.6210642E-04 | -5.1547775E-04 | -7.176613E-04 | 6.0961095E-04 | -1.8934937E-04 | 8.556618E-06 |
| 11 | 0 | 6.0059266E-03 | -1.0130481E-02 | 6.862911E-03 | -1.217826E-03 | -7.3636161E-04 | 2.4605836E-04 | 6.7182256E-05 |

| surface | A10 | A11 |
|---|---|---|
| 3 | 6.047655E-06 | 0 |
| 10 | 3.5780252E-06 | -1.8091868E-07 |
| 11 | -3.8997464E-05 | 4.6757708E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.82 | mm | 0.0193 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
