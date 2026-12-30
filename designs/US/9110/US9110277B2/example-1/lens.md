# Projection zoom lens, 9 elements, 14.37 to 17.24 mm, f/1.58 to 1.67

- lens: US9110277B2/example-1
- source: US9110277B2
- example: Example 1, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 14.37 to 17.24
- f_number: 1.58 to 1.67
- half_field_deg: 30.6 to 26.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection zoom lens". It has 9 elements with
3 aspheric surfaces. The focal length is 14.37 to 17.24 mm at f/1.58 to 1.67, with a half field of
30.6 to 26.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | d9 | d16 | object distance |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.37 | 1.58 | 30.6 | 8.29 | 16.29 | 7.08 | 1 | 1800 |
| 2 | 15.8 | 1.62 | 28 | 7.27 | 12.13 | 8.89 | 4.06 | 1800 |
| 3 | 17.24 | 1.67 | 26.1 | 7.97 | 6.75 | 9.74 | 7.88 | 1800 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.694 | 1.8 | 1.62299 / 58.20 |  |
| 2 | 17.749 | d2 | air |  |
| 3 | 45 | 2.2 | 1.51633 / 64.10 | asphere |
| 4 | 16.332 | 7.83 | air | asphere |
| 5 | 33.72 | 4 | 1.80518 / 25.40 |  |
| 6 | 98.124 | d6 | air |  |
| 7 | 36.887 | 5.6 | 1.72342 / 38.00 |  |
| 8 | -24.965 | 1.2 | 1.69895 / 30.10 |  |
| 9 | -777.034 | d9 | air |  |
| 10 | infinity | 8.27 | air | stop |
| 11 | -14.56 | 1.6 | 1.80518 / 25.40 |  |
| 12 | 122.854 | 0.8 | air |  |
| 13 | -98.298 | 4 | 1.58913 / 61.10 |  |
| 14 | -21.542 | 1.13 | air | asphere |
| 15 | -2909.418 | 6.2 | 1.51633 / 64.10 |  |
| 16 | -17.032 | d16 | air |  |
| 17 | 34.29 | 5 | 1.58913 / 61.10 |  |
| 18 | -133.479 | 6 | air |  |
| 19 | infinity | 25.75 | 1.51633 / 64.10 | plane plate |
| 20 | infinity | 3.35 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.0644E-08 | 0 | 0 | 0 |
| 4 | -0.5769 | -1.9978E-05 | -3.7924E-08 | -6.716E-11 | -1.497E-13 |
| 14 | 0 | 1.9114E-05 | 7.0588E-08 | 2.316E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.37 | mm | 0.287 | printed | Tables 1 to 4 |
| f_2 | focal length | position 2 | 15.8 | mm | 0.316 | printed | Tables 1 to 4 |
| f_3 | focal length | position 3 | 17.24 | mm | 0.345 | printed | Tables 1 to 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths are about 0.2 mm (1 to 2 %) shorter than printed at every position,
  in all seven examples. At the printed screen distance the image lies within 0.1 mm of the printed
  place and is sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
