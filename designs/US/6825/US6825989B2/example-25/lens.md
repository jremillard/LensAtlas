# Zoom lens, 19 elements, 7.26001 to 74.74863 mm, f/2.8 to 3.5

- lens: US6825989B2/example-25
- source: US6825989B2
- example: Example 25 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.26001 to 74.74863
- f_number: 2.8 to 3.5
- half_field_deg: 38.37 to 4.12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 19 elements and 3 aspheric
surfaces. The focal length is 7.26001 to 74.74863 mm at f/2.8 to 3.5, with a half field of 38.37 to
4.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d16 | d21 | d24 | d29 | d35 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.26001 | 2.8 | 38.37 | 1.71542 | 44.90072 | 19.05859 | 1.5 | 8.15011 | 4.65995 | 1.24 |
| 2 | 23.29997 | 3.5 | 13 | 30.14291 | 12.40034 | 8.36633 | 12.212 | 6.36382 | 6.4265 | 1.24 |
| 3 | 74.74863 | 3.5 | 4.12 | 58.15917 | 2.55088 | 0.99888 | 22.72088 | 5.19171 | 4.45718 | 1.24 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.0583 | 2.6 | 1.84666 / 23.78 | element 1 |
| 2 | 75.8265 | 0.2052 | air |  |
| 3 | 78.8734 | 6.6854 | 1.497 / 81.54 | element 2 |
| 4 | -1567.5318 | 0.2 | air |  |
| 5 | 66.2728 | 5.0118 | 1.6968 / 55.53 | element 3 |
| 6 | 235.6712 | d6 | air |  |
| 7 | 304.4445 | 1.7 | 1.7725 / 49.6 | element 4 |
| 8 | 16.9298 | 8.3012 | air |  |
| 9 | -67.4212 | 1.5 | 1.7725 / 49.6 | element 5 |
| 10 | 58.4741 | 4.0559 | air |  |
| 11 | -33.1641 | 1.179 | 1.48749 / 70.23 | element 6 |
| 12 | 123.446 | 4.7343 | 1.68893 / 31.07 | element 7 |
| 13 | -32.8044 | d13 | air | asphere |
| 14 | -13.3788 | 1.3 | 1.7725 / 49.6 | element 8 |
| 15 | -14.1982 | 0.9997 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 21.1913 | 5.3343 | 1.497 / 81.54 | element 9, asphere |
| 18 | -53.8005 | 0.3147 | air |  |
| 19 | 53.605 | 1.101 | 1.8061 / 40.92 | element 10 |
| 20 | 16.084 | 5.1135 | 1.497 / 81.54 | element 11 |
| 21 | -142.9938 | d21 | air |  |
| 22 | -42.8783 | 0.9 | 1.51633 / 64.14 | element 12 |
| 23 | 13.9697 | 3.3288 | 1.84666 / 23.78 | element 13 |
| 24 | 21.2945 | d24 | air |  |
| 25 | 31.1501 | 4.3266 | 1.497 / 81.54 | element 14, asphere |
| 26 | -23.5905 | 0.15 | air |  |
| 27 | 911.4978 | 4.2792 | 1.618 / 63.33 | element 15 |
| 28 | -15.3539 | 1 | 1.84666 / 23.78 | element 16 |
| 29 | -50.569 | d29 | air |  |
| 30 | infinity | 16 | 1.51633 / 64.14 | element 17 |
| 31 | infinity | 1 | air |  |
| 32 | infinity | 2.6 | 1.54771 / 62.84 | element 18 |
| 33 | infinity | 1 | air |  |
| 34 | infinity | 0.75 | 1.51633 / 64.14 | element 19 |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -7.0043E-06 | -5.4249E-09 | 3.0262E-12 |
| 17 | 0 | -1.8414E-05 | -1.4788E-08 | 5.9114E-11 |
| 25 | 0 | -2.1192E-05 | -1.369E-08 | 1.3573E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.26001 | mm | 0.029 | printed | Example 25 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.24 | mm | 0.04356006 | printed | Example 25 in text.md |
| f_2 | focal length | position 2 | 23.29997 | mm | 0.0932 | printed | Example 25 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.24 | mm | 0.13979982 | printed | Example 25 in text.md |
| f_3 | focal length | position 3 | 74.74863 | mm | 0.299 | printed | Example 25 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.24 | mm | 0.44849178 | printed | Example 25 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The zooming data print the focal lengths in the line of the F-number and the reverse; they were
  exchanged.
- The table was read by an AI from the text of the patent and traced before it was taken.
