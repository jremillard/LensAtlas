# Zoom lens, 8 elements, 38.002 to 115 mm, f/4.28 to 10.92

- lens: US6327100B1/example-24
- source: US6327100B1
- example: Example 24 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.002 to 115
- f_number: 4.28 to 10.92
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 8 elements and 5
aspheric surfaces. The focal length is 38.002 to 115 mm at f/4.28 to 10.92. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d2 | d4 | d7 | d10 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 38.002 | 4.28 | 0.35 | 2 | 2.26766 | 8.91049 | 7.088 |
| 2 | 73 | 7.323 | 1.78561 | 8.98372 | 1.50702 | 3.22697 | 28.774 |
| 3 | 115 | 10.92 | 2.11023 | 13.09008 | 1.1426 | 0.95 | 54.31 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.4546 | 3.05 | 1.51633 / 64.14 | element 1, asphere |
| 2 | -671.8706 | d2 | air |  |
| 3 | -62.6335 | 1 | 1.79952 / 42.22 | element 2 |
| 4 | 32.4674 | d4 | air |  |
| 5 | -26.3881 | 1.1382 | 1.497 / 81.54 | element 3, asphere |
| 6 | -35.746 | 0.7146 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 16.9552 | 5.673 | 1.84666 / 23.78 | element 4 |
| 9 | 10.6607 | 5.2733 | 1.53996 / 59.46 | element 5 |
| 10 | -17.7599 | d10 | air | asphere |
| 11 | -14.1323 | 0.5 | 1.7725 / 49.6 | element 6, asphere |
| 12 | -44.7798 | 0.1054 | air |  |
| 13 | -40.8798 | 3.95 | 1.80518 / 25.42 | element 7 |
| 14 | -16.4958 | 1.3147 | air |  |
| 15 | -12.8273 | 1.5 | 1.6968 / 55.53 | element 8, asphere |
| 16 | -248.8666 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.2252E-06 | 5.9088E-08 | 2.7236E-10 | 4.5907E-13 |
| 5 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 10 | 0 | 9.2344E-05 | 1.8561E-07 | -6.8685E-09 | 9.0798E-11 |
| 11 | 0 | 9.3383E-05 | 5.0709E-07 | -8.0068E-09 | 9.0706E-12 |
| 15 | 0 | 1.4397E-05 | -9.9242E-08 | 1.2126E-09 | 2.3789E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.002 | mm | 0.152 | printed | Example 24 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.088 | mm | 0.228012 | printed | Example 24 in text.md |
| f_2 | focal length | position 2 | 73 | mm | 0.292 | printed | Example 24 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 28.774 | mm | 0.438 | printed | Example 24 in text.md |
| f_3 | focal length | position 3 | 115 | mm | 0.46 | printed | Example 24 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 54.31 | mm | 0.69 | printed | Example 24 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
