# Zoom lens, 6 elements, 4.53489 to 12.89037 mm, f/2.7246 to 4.5292

- lens: US6809879B2/example-7
- source: US6809879B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.53489 to 12.89037
- f_number: 2.7246 to 4.5292
- half_field_deg: 33.1 to 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 6 elements and 2 aspheric surfaces. The focal length is 4.53489 to 12.89037 mm at
f/2.7246 to 4.5292, with a half field of 33.1 to 12.4 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.53489 | 2.7246 | 33.1 | 13.41716 | 2.53628 | 1.4 |
| 2 | 8.692 | 3.4964 | 18.2 | 3.93742 | 6.78431 | 2.11513 |
| 3 | 12.89037 | 4.5292 | 12.4 | 1.5 | 13.38548 | 1.18421 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.8905 | 0.7 | 1.7432 / 49.34 | element 1 |
| 2 | 4.9825 | 1.5 | air | asphere |
| 3 | 8.2609 | 1.8 | 1.84666 / 23.78 | element 2 |
| 4 | 16.6551 | d4 | air |  |
| 5 | infinity | 1.2 | air | stop |
| 6 | 4.1386 | 2.4 | 1.7432 / 49.34 | element 3, asphere |
| 7 | 15 | 0.5 | 1.78472 / 25.68 | element 4 |
| 8 | 3.7176 | 0.4 | air |  |
| 9 | 15.314 | 1.3 | 1.6968 / 55.53 | element 5 |
| 10 | -14.0582 | d10 | air |  |
| 11 | 14.3452 | 1.8 | 1.48749 / 70.23 | element 6 |
| 12 | -20.9119 | d12 | air |  |
| 13 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 14 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.8 | air |  |
| 16 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.2095 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -9.5137E-04 | 2.9365E-05 | -2.824E-06 |
| 6 | 0 | -8.28E-04 | -2.606E-05 | -1.8567E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.53489 | mm | 0.0181 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 8.692 | mm | 0.0348 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 12.89037 | mm | 0.0516 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.2095 | mm | 0.05 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.2095 | mm | 0.05 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.2095 | mm | 0.05 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
