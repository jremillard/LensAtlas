# Zoom lens, 9 elements, 39 to 135 mm, f/4.8 to 12.5

- lens: US5969880A/example-3
- source: US5969880A
- example: Example 3, TABLE 3 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 135
- f_number: 4.8 to 12.5
- half_field_deg: 28.5 to 9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 9
elements and 3 aspheric surfaces. The focal length is 39 to 135 mm at f/4.8 to 12.5, with a half
field of 28.5 to 9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The surface numbers count the diaphragm; the patent does not.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 39 | 4.8 | 28.5 | 2.41 | 13.38 | 9.99 |
| 2 | 70 | 7.8 | 16.8 | 9.68 | 7.07 | 29.37 |
| 3 | 135 | 12.5 | 9 | 16.35 | 2.3 | 67.21 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.16 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | -34 | 0.1 | air |  |
| 3 | 42.69 | 3.4 | 1.48749 / 70.2 | element 2 |
| 4 | -42.69 | d4 | air |  |
| 5 | -19.5 | 1.5 | 1.883 / 40.8 | element 3 |
| 6 | 69.97 | 0.35 | air |  |
| 7 | 24.582 | 1.5 | 1.834 / 37.2 | element 4 |
| 8 | 9 | 3.84 | 1.69895 / 30.1 | element 5 |
| 9 | -43.469 | 1.79 | air |  |
| 10 | 35.5 | 2 | 1.84666 / 23.8 | element 6 |
| 11 | 14.548 | 3.5 | 1.66625 | element 7 |
| 12 | -22.071 | 1 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | -49.365 | 2.72 | 1.58547 / 29.9 | element 8, asphere |
| 15 | -22.95 | 3.45 | air | asphere |
| 16 | -9.68 | 1.5 | 1.6968 / 55.5 | element 9 |
| 17 | -132.397 | d17 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 8.6288E-06 | -2.5464E-07 | 0 |
| 14 | 0 | 7.7628E-05 | -4.6815E-07 | 9.9224E-09 |
| 15 | 0 | -1.9268E-05 | -3.1624E-07 | -2.5345E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Example 3, TABLE 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.99 | mm | 0.234 | printed | Example 3, TABLE 3 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | Example 3, TABLE 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 29.37 | mm | 0.42 | printed | Example 3, TABLE 3 in text.md |
| f_3 | focal length | position 3 | 135 | mm | 0.54 | printed | Example 3, TABLE 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 67.21 | mm | 0.81 | printed | Example 3, TABLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
