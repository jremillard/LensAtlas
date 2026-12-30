# Camera lens, 5 elements, 29.04 to 96.2 mm, f/6 to 8.4

- lens: US5886829A/example-2
- source: US5886829A
- example: TABLES 2A to 2C in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 29.04 to 96.2
- f_number: 6 to 8.4
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by Eastman Kodak Company from the patent "Compact zoom lens with a large zoom ratio".
It has 5 elements and 3 aspheric surfaces. The focal length is 29.04 to 96.2 mm at f/6 to 8.4. The
table gives 5 positions.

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

| position | focal length | F-number | d3 | d8 | d10 |
|---|---|---|---|---|---|
| 1 | 29.04 | 6 | 2.5 | 11.606 | 6.11 |
| 2 | 43.41 | 6.63 | 7.103 | 7.009 | 16.24 |
| 3 | 58.2 | 7.27 | 9.752 | 4.359 | 26.46 |
| 4 | 69.43 | 7.5 | 11.1 | 3.011 | 34.12 |
| 5 | 96.2 | 8.4 | 13.172 | 0.94 | 52.25 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.547 | 2.892 | 1.617 / 60.32 | SK16, element 1, asphere |
| 2 | -80.623 | 1 | 1.809 / 39.6 | S-LAH63, element 2 |
| 3 | 23.418 | d3 | air |  |
| 4 | infinity | 4 | air | stop |
| 5 | -7.556 | 1.2 | 1.498 / 81.5 | S-FPL51, element 3 |
| 6 | -11.068 | 0.2 | air |  |
| 7 | 48.316 | 4.226 | 1.514 / 64.2 | BK7, element 4 |
| 8 | -10.944 | d8 | air | asphere |
| 9 | -11.383 | 1.2 | 1.514 / 64.2 | BK7, element 5, asphere |
| 10 | 78.389 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.67534 | -4.5602E-05 | 2.0976E-07 | -4.313E-08 | 1.2576E-09 | -1.8555E-11 | 9.3205E-14 | 0 | 0 |
| 8 | -1.10399 | 2.1189E-05 | 1.6043E-07 | -5.6774E-08 | 4.8519E-09 | -1.5973E-10 | 1.7762E-12 | 0 | 0 |
| 9 | -0.91835 | 5.843E-05 | 6.0454E-07 | -1.9442E-08 | 3.9056E-10 | -7.3772E-12 | 5.7137E-14 | 3.9965E-17 | -1.5986E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.04 | mm | 0.16 | printed | TABLES 2A to 2C in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6.11 | mm | 0.12 | printed | TABLES 2A to 2C in text.md |
| f_2 | focal length | position 2 | 43.41 | mm | 0.16 | printed | TABLES 2A to 2C in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 16.24 | mm | 0.12 | printed | TABLES 2A to 2C in text.md |
| f_3 | focal length | position 3 | 58.2 | mm | 0.16 | printed | TABLES 2A to 2C in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 26.46 | mm | 0.12 | printed | TABLES 2A to 2C in text.md |
| f_4 | focal length | position 4 | 69.43 | mm | 0.16 | printed | TABLES 2A to 2C in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 34.12 | mm | 0.12 | printed | TABLES 2A to 2C in text.md |
| f_5 | focal length | position 5 | 96.2 | mm | 0.16 | printed | TABLES 2A to 2C in text.md |
| bf_5 | paraxial focus from the last surface | position 5 | 52.25 | mm | 0.12 | printed | TABLES 2A to 2C in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are at the e line (546.1 nm). The Abbe numbers are the printed ones.
- The stop has no surface number in the patent. It is an extra row here, so later surfaces have a
  number one higher than printed.
- The second column of aspheric terms is headed R_5. It belongs to R_7, which the table marks as the
  asphere: only there do rays from the edge of the picture come together, and the conic constant is
  close to the one of R_7 in Example 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
