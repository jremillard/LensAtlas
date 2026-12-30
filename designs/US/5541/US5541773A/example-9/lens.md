# Zoom lens for a compact camera, 6 elements, 39.3 to 87.3 mm, f/3.6 to 8

- lens: US5541773A/example-9
- source: US5541773A
- example: Example 9, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 87.3
- f_number: 3.6 to 8
- half_field_deg: 28.19 to 13.89
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact 35 mm film camera. Two groups: the first is positive, the second negative;
zooming changes the one space between them. 6 elements, 4 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 39.3 | 3.6 | 28.19 | 15.8994 | 8.12 |
| 2 | 58.6 | 5.3 | 20.01 | 8.2564 | 26.36 |
| 3 | 87.3 | 8 | 13.89 | 3.2397 | 53.12 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -584.9799 | 1.722 | 1.52540 / 56.25 | element 1, asphere |
| 2 | -301.5062 | 5.152 | air | asphere |
| 3 | -100.3465 | 1.786 | 1.74950 / 35.27 | element 2 |
| 4 | 33.5048 | 3.252 | 1.51633 / 64.15 | element 3 |
| 5 | -28.8051 | 0.667 | air |  |
| 6 | 86.8929 | 3.092 | 1.50378 / 66.81 | element 4 |
| 7 | -23.6539 | 1.149 | air | asphere |
| 8 | infinity | d8 | air | stop |
| 9 | -37.0803 | 4.067 | 1.61293 / 37.00 | element 5 |
| 10 | -18.1939 | 4.4773 | air |  |
| 11 | -12.4461 | 0.993 | 1.72600 / 53.56 | element 6, asphere |
| 12 | -259.7439 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -7.5417 | -2.2134E-04 | 1.6151E-08 | 1.0884E-08 | -4.1095E-11 |
| 2 | -11.0283 | -1.8566E-04 | 4.6816E-07 | 8.1391E-09 | -3.6921E-11 |
| 7 | 0 | -7.8408E-07 | -1.3307E-07 | 3.4306E-09 | -2.1929E-11 |
| 11 | 0 | 3.2084E-05 | -5.9633E-08 | 3.2509E-09 | -7.0634E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.7074 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 58.6 | mm | 1.0548 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 87.3 | mm | 1.5714 | printed | lens table of Example 9 in text.md |
| bf_1 | back focal distance | position 1 | 8.12 | mm | 0.02 | printed | lens table of Example 9 in text.md |
| bf_2 | back focal distance | position 2 | 26.36 | mm | 0.026 | printed | lens table of Example 9 in text.md |
| bf_3 | back focal distance | position 3 | 53.12 | mm | 0.053 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text leaves out the end of row 10 and the start of row 11: the thickness d10 and the radius
  r11 are missing. They are calculated from the three printed back focal distances: d10 = 4.4773 and
  r11 = -12.4461. With these two numbers all three distances follow within 0.0003 mm. Example 10, a
  similar lens, has 4.474 and -12.8237.
- The focal lengths in the head of the table are the design values; the calculated ones are up to
  0.8 percent off, in most examples alike. The printed back focal distances follow to 0.02 mm, which
  proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
