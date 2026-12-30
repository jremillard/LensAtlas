# Zoom lens, 10 elements, 7.62 to 37.27 mm, f/2.8 to 4.3

- lens: US7283310B2/example-7
- source: US7283310B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.62 to 37.27
- f_number: 2.8 to 4.3
- half_field_deg: 31.6 to 6.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and imaging system incorporating it".
It has 10 elements and 2 aspheric surfaces. The focal length is 7.62 to 37.27 mm at f/2.8 to 4.3,
with a half field of 31.6 to 6.53 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 7.62 | 2.8 | 31.6 | 0.8 | 23.6 | 7.7 | 1.37 |
| 2 | 16.9 | 3.3 | 14.26 | 12.885 | 8.55 | 8.62 | 4.07 |
| 3 | 37.27 | 4.3 | 6.53 | 23.456 | 1.5 | 16.37 | 2.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.547 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 28.125 | 3.74 | 1.741 / 52.64 | element 2 |
| 3 | -515.323 | d3 | air |  |
| 4 | 113.058 | 0.85 | 1.883 / 40.76 | element 3 |
| 5 | 9.726 | 2.1 | air |  |
| 6 | 49.992 | 0.8 | 1.72916 / 54.68 | element 4 |
| 7 | 15.477 | 1.2 | air |  |
| 8 | 12.924 | 2.2 | 1.84666 / 23.78 | element 5 |
| 9 | 31.975 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 8.72 | 2.3 | 1.6935 / 53.2 | element 6, asphere |
| 12 | -50.924 | 0.1 | air | asphere |
| 13 | 6.499 | 2.5 | 1.497 / 81.54 | element 7 |
| 14 | 12.219 | 0.01 | 1.56384 / 60.67 | element 8 |
| 15 | 12.219 | 0.8 | 1.84666 / 23.78 | element 9 |
| 16 | 4.3 | d16 | air |  |
| 17 | 10.928 | 2.2 | 1.48749 / 70.23 | element 10 |
| 18 | 112.609 | d18 | air |  |
| 19 | infinity | 0.95 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.6 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -1.7632 | 0.00020904 | 1.3037e-06 | -2.7669e-08 |
| 12 | -11.2945 | 7.5754e-05 | 1.3305e-06 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.62 | mm | 0.0305 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 16.9 | mm | 0.0676 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 37.27 | mm | 0.149 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table prints d3 = 11.18 and 20.49 at positions 2 and 3, copied from Example 5. With them the
  focal length is 4 and 8 % too short and the image is out of place. One number for each position
  brings back the printed focal length and the image distance together: 12.885 and 23.456,
  calculated and entered here. Examples 8 and 9 have 13.35 / 23.09 and 14.60 / 24.11.
