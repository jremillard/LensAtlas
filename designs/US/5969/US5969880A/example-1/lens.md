# Zoom lens, 8 elements, 39.03 to 135 mm, f/4.7 to 12

- lens: US5969880A/example-1
- source: US5969880A
- example: Example 1, TABLE 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.03 to 135
- f_number: 4.7 to 12
- half_field_deg: 28.5 to 9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements and 2 aspheric surfaces. The focal length is 39.03 to 135 mm at f/4.7 to 12, with a half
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
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 39.03 | 4.7 | 28.5 | 2.5 | 13.95 | 9.88 |
| 2 | 69.99 | 7.4 | 16.8 | 9.4 | 7.41 | 29.7 |
| 3 | 135 | 12 | 9 | 17.45 | 2.3 | 66.55 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.1 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | -50.992 | 0.1 | air |  |
| 3 | 33.209 | 3.35 | 1.48749 / 70.2 | element 2 |
| 4 | -71.4 | d4 | air |  |
| 5 | -20.138 | 1.5 | 1.883 / 40.8 | element 3 |
| 6 | 20.138 | 3.06 | 1.71736 / 29.5 | element 4 |
| 7 | -62.447 | 3.07 | air |  |
| 8 | 18.66 | 2.62 | 1.84666 / 23.8 | element 5 |
| 9 | 13.34 | 3.71 | 1.58636 | element 6 |
| 10 | -19.635 | 1.3 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | -114.387 | 2.6 | 1.58547 / 29.9 | element 7, asphere |
| 13 | -32.055 | 3.65 | air |  |
| 14 | -10.45 | 1.5 | 1.72916 / 54.7 | element 8 |
| 15 | -146.467 | d15 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 5.7364E-05 | -2.8134E-08 | 0 |
| 12 | 0 | 8.5525E-05 | -2.0968E-07 | 7.0435E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.03 | mm | 0.156 | printed | Example 1, TABLE 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.88 | mm | 0.23418 | printed | Example 1, TABLE 1 in text.md |
| f_2 | focal length | position 2 | 69.99 | mm | 0.28 | printed | Example 1, TABLE 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 29.7 | mm | 0.41994 | printed | Example 1, TABLE 1 in text.md |
| f_3 | focal length | position 3 | 135 | mm | 0.54 | printed | Example 1, TABLE 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 66.55 | mm | 0.81 | printed | Example 1, TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
