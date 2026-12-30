# Zoom lens, 9 elements, 39.3 to 111 mm, f/4 to 9

- lens: US5793533A/example-1
- source: US5793533A
- example: Example 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 111
- f_number: 4 to 9
- half_field_deg: 28.3 to 10.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 9
elements and 3 aspheric surfaces. The focal length is 39.3 to 111 mm at f/4 to 9, with a half field
of 28.3 to 10.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.9 behind surface 12, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 39.3 | 4 | 28.3 | 3.14 | 13.88 | 11.17 |
| 2 | 60 | 6 | 19.2 | 8.6 | 8.41 | 25.07 |
| 3 | 111 | 9 | 10.8 | 14.88 | 2.67 | 57.52 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.706 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | -44.598 | 0.1 | air |  |
| 3 | 31.662 | 3.3 | 1.48749 / 70.2 | element 2 |
| 4 | -58.132 | d4 | air |  |
| 5 | -16.515 | 1.4 | 1.7859 / 44.2 | element 3 |
| 6 | 16.671 | 1.94 | 1.80518 / 25.4 | element 4 |
| 7 | 65.423 | 0.2 | air |  |
| 8 | 23.2 | 1.4 | 1.62004 / 36.3 | element 5 |
| 9 | 9.551 | 3.67 | 1.58913 / 61.2 | element 6 |
| 10 | -85.422 | 0.2 | air |  |
| 11 | 53.188 | 2.93 | 1.58913 / 61.2 | element 7 |
| 12 | -17.646 | d12 | air | asphere |
| 13 | -248.492 | 2.86 | 1.58547 / 29.9 | element 8, asphere |
| 14 | -32.136 | 3.32 | air | asphere |
| 15 | -11.512 | 1.5 | 1.7725 / 49.6 | element 9 |
| 16 | -318.112 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 6.30085E-05 | -5.16754E-08 | 1.05593E-09 | 0 |
| 13 | -1 | 5.39342E-05 | 9.9159E-08 | -1.42415E-09 | 3.46817E-11 |
| 14 | 0 | -1.51596E-05 | -1.38459E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.17 | mm | 0.2358 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 25.07 | mm | 0.36 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 111 | mm | 0.444 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 57.52 | mm | 0.666 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
