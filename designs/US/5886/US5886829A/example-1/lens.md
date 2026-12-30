# Camera lens, 5 elements, 30.9 to 72.82 mm, f/4.9 to 7.75

- lens: US5886829A/example-1
- source: US5886829A
- example: TABLES 1A to 1C in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 30.9 to 72.82
- f_number: 4.9 to 7.75
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by Eastman Kodak Company from the patent "Compact zoom lens with a large zoom ratio".
It has 5 elements and 2 aspheric surfaces. The focal length is 30.9 to 72.82 mm at f/4.9 to 7.75.
The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d4 | d8 | d10 |
|---|---|---|---|---|---|
| 1 | 30.9 | 4.9 | 2.219 | 7.494 | 8.7 |
| 2 | 38.29 | 5.5 | 4.221 | 5.502 | 13.74 |
| 3 | 47.44 | 6.16 | 5.94 | 3.773 | 19.9 |
| 4 | 58.78 | 6.91 | 7.432 | 2.281 | 27.44 |
| 5 | 72.82 | 7.75 | 8.713 | 1 | 36.68 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.9567 | 3.26 | 1.609 / 43.9 | BAF4, element 1 |
| 2 | -56.759 | 1 | 1.769 / 26.5 | SF14, element 2 |
| 3 | 19.8575 | 4 | air |  |
| 4 | infinity | d4 | air | stop |
| 5 | -7.7185 | 1 | 1.498 / 81.6 | S-FPL51, element 3 |
| 6 | -12.6465 | 0.25 | air |  |
| 7 | 25.9235 | 4.474 | 1.502 / 56.4 | K10, element 4 |
| 8 | -10.179 | d8 | air | asphere |
| 9 | -10.213 | 1.7 | 1.586 / 61.3 | SK5, element 5, asphere |
| 10 | 207.317 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 8 | -1.0739 | 5.516E-05 | 9.344E-06 | -6.921E-07 | 2.442E-08 | -4.209E-10 | 2.769E-12 | 0 | 0 |
| 9 | -0.2371 | 1.618E-04 | 3.103E-06 | -2.277E-07 | 7.998E-09 | -1.411E-10 | 6.14E-13 | 1.293E-14 | -1.274E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.9 | mm | 0.15 | printed | TABLES 1A to 1C in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.7 | mm | 0.12 | printed | TABLES 1A to 1C in text.md |
| f_2 | focal length | position 2 | 38.29 | mm | 0.15 | printed | TABLES 1A to 1C in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 13.74 | mm | 0.12 | printed | TABLES 1A to 1C in text.md |
| f_3 | focal length | position 3 | 47.44 | mm | 0.15 | printed | TABLES 1A to 1C in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 19.9 | mm | 0.12 | printed | TABLES 1A to 1C in text.md |
| f_4 | focal length | position 4 | 58.78 | mm | 0.15 | printed | TABLES 1A to 1C in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 27.44 | mm | 0.12 | printed | TABLES 1A to 1C in text.md |
| f_5 | focal length | position 5 | 72.82 | mm | 0.15 | printed | TABLES 1A to 1C in text.md |
| bf_5 | paraxial focus from the last surface | position 5 | 36.68 | mm | 0.12 | printed | TABLES 1A to 1C in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are at the e line (546.1 nm). The Abbe numbers are the printed ones.
- The stop has no surface number in the patent. It is an extra row here, so later surfaces have a
  number one higher than printed.
- At zoom position 4 the space S_2 is printed as 7.732. Used here: 7.432. S_2 and S_4 add up to
  9.713 at the other positions, and only so the focal length and the back focal length follow.
- The printed lengths L_v are 0.03 to 0.4 mm shorter than the table gives.
- The table was read by an AI from the text of the patent and traced before it was taken.
