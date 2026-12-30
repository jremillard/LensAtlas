# Zoom lens, 10 elements, 29 to 57.997 mm, f/2.9 to 5.49

- lens: US5956185A/example-2
- source: US5956185A
- example: Second example, TABLE 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29 to 57.997
- f_number: 2.9 to 5.49
- half_field_deg: 37.23 to 20.27
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact camera zoom lens system".
It has 10 elements and 1 aspheric surface. The focal length is 29 to 57.997 mm at f/2.9 to 5.49,
with a half field of 37.23 to 20.27 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d18 |
|---|---|---|---|---|---|---|
| 1 | 29 | 2.9 | 37.23 | 3.8905 | 8.8773 | 5.997 |
| 2 | 57.997 | 5.49 | 20.27 | 9.246 | 1 | 33.736 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.393 | 1.56 | 1.84666 / 23.78 | element 1 |
| 2 | -29.446 | 0.1 | air |  |
| 3 | -145.958 | 2.2 | 1.56907 / 71.3 | element 2 |
| 4 | -20.154 | d4 | air |  |
| 5 | -17.432 | 0.8 | 1.62041 / 60.34 | element 3 |
| 6 | 8.268 | 3.25 | 1.81474 / 37.03 | element 4 |
| 7 | 200 | 0.19 | air | asphere |
| 8 | 1999.8 | 3.85 | 1.497 / 81.61 | element 5 |
| 9 | -20.176 | 0.12 | air |  |
| 10 | -135.644 | 6 | 1.5924 / 68.3 | element 6 |
| 11 | -8.175 | 1.2 | 1.84666 / 23.78 | element 7 |
| 12 | -13.54 | d12 | air |  |
| 13 | -54.766 | 1.99 | 1.84666 / 23.78 | element 8 |
| 14 | -26.246 | 0.12 | air |  |
| 15 | -75.802 | 1.2 | 1.62299 / 58.12 | element 9 |
| 16 | 35.567 | 6.48 | air |  |
| 17 | -14.223 | 1.2 | 1.7725 / 49.62 | element 10 |
| 18 | -40.331 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -97.78951817 | 1.133423111E-04 | 2.454643376E-07 | 6.44797026E-09 | -4.312734797E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Second example, TABLE 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 5.997 | mm | 0.174 | printed | Second example, TABLE 3 in text.md |
| f_2 | focal length | position 2 | 57.997 | mm | 0.232 | printed | Second example, TABLE 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 33.736 | mm | 0.347982 | printed | Second example, TABLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it between the first and the second lens group and lets it move with the
  second one, but the table does not have it. The first surface of the second group is used.
- The longest focal length is printed as 58.997 mm. Used here: 57.997 mm; the table gives 57.992 and
  the printed back focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
