# Wide-angle lens, 6 elements, 3.312 mm, f/2.26

- lens: US10054791B2/example-3
- source: US10054791B2
- example: Example 3, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.312
- f_number: 2.26
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements and 4 aspheric surfaces. The focal length is 3.312 mm at f/2.26, with a half field of
65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.3786 | 1.02 | 1.58313 / 59.38 | element 1 |
| 2 | 3.2332 | 2.583 | air |  |
| 3 | -16.2066 | 1.8749 | 1.8061 / 40.93 | element 2, asphere |
| 4 | -9.4864 | 1.761 | air | asphere |
| 5 | infinity | 0.25 | air | stop |
| 6 | 212.1128 | 0.8567 | 1.95906 / 17.47 | element 3 |
| 7 | 20.7117 | 2.0115 | air |  |
| 8 | 9.4219 | 2.0465 | 1.8061 / 40.93 | element 4, asphere |
| 9 | -9.1476 | 0.1549 | air | asphere |
| 10 | 9.2275 | 3.1492 | 1.61881 / 63.85 | element 5 |
| 11 | -5.042 | 0.284 | air |  |
| 12 | -4.1226 | 0.7999 | 1.95906 / 17.47 | element 6 |
| 13 | -17.3321 | 4.1164 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 3.9943054 | -3.4305098E-04 | -9.8793083E-05 | 3.4851534E-05 | -2.9967738E-06 | -4.512512E-08 | 1.8338019E-08 |
| 4 | -4.2075243 | -1.6248734E-04 | -1.0979007E-05 | 7.7385234E-06 | 1.4849994E-07 | 1.4258051E-08 | 7.2166943E-09 |
| 8 | -3.8591645 | 3.002134E-04 | -9.0667963E-05 | -1.1500681E-06 | 3.8849226E-07 | -6.107112E-08 | -8.3794403E-08 |
| 9 | -1.059096017 | -1.013901E-04 | -6.0973192E-05 | -1.7379319E-07 | -7.6958361E-07 | -1.1377396E-08 | -1.5655533E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3117 | mm | 0.0132 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 4.12 | mm | 0.0165 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
