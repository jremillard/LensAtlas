# Zoom lens, 8 elements, 29 to 77.3 mm, f/3.6 to 8.5

- lens: US5363243A/example-2
- source: US5363243A
- example: Example 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 77.3
- f_number: 3.6 to 8.5
- half_field_deg: 36.6 to 15.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements and 2 aspheric surfaces. The focal length is 29 to 77.3 mm at f/3.6 to 8.5, with a half
field of 36.6 to 15.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 9. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 |
|---|---|---|---|---|---|---|
| 1 | 29 | 3.6 | 36.6 | 3.79 | 10.63 | 8.1 |
| 2 | 50 | 6 | 23.1 | 6.98 | 5.15 | 27.19 |
| 3 | 77.3 | 8.5 | 15.5 | 9.74 | 2.35 | 51.18 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.99 | 1.5 | 1.804 / 46.6 | element 1 |
| 2 | -202.084 | 3.6 | air |  |
| 3 | 165.024 | 3.8 | 1.6968 / 55.5 | element 2 |
| 4 | -31.924 | d4 | air |  |
| 5 | -19.914 | 3.49 | 1.804 / 46.6 | element 3, asphere |
| 6 | -207.063 | 2.84 | air |  |
| 7 | 16.82 | 2.3 | 1.80518 / 25.4 | element 4 |
| 8 | 11.942 | 6.67 | 1.58913 / 61.2 | element 5 |
| 9 | -16.085 | d9 | air | asphere |
| 10 | -34.131 | 2.78 | 1.80518 / 25.4 | element 6 |
| 11 | -18.175 | 0.1 | air |  |
| 12 | -54.094 | 1.3 | 1.7725 / 49.6 | element 7 |
| 13 | 1968.945 | 3.61 | air |  |
| 14 | -13.182 | 1.4 | 1.83481 / 42.7 | element 8 |
| 15 | -185.635 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -4.0328626E-05 | -3.0242012E-07 | 1.4154205E-09 |
| 9 | 0 | 7.6751422E-05 | 9.2777629E-08 | 1.4241736E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.1 | mm | 0.174 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 27.19 | mm | 0.3 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 77.3 | mm | 0.309 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 51.18 | mm | 0.4638 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric coefficients of surfaces 5 and 9 are printed with the same digits in examples 1 to 4.
  Here they give a sharp image.
- The table gives 76.94 mm for the long focal length, 0.5 % less than printed (77.3).
- The table was read by an AI from the text of the patent and traced before it was taken.
