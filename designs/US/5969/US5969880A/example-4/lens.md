# Zoom lens, 9 elements, 39.01 to 135 mm, f/4.7 to 12

- lens: US5969880A/example-4
- source: US5969880A
- example: Example 4, TABLE 4 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.01 to 135
- f_number: 4.7 to 12
- half_field_deg: 28.5 to 9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 9
elements and 2 aspheric surfaces. The focal length is 39.01 to 135 mm at f/4.7 to 12, with a half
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
| 1 | 39.01 | 4.7 | 28.5 | 2.5 | 14.21 | 9.86 |
| 2 | 69.98 | 7.5 | 16.8 | 9.59 | 7.51 | 29.71 |
| 3 | 135 | 12 | 9 | 17.45 | 2.3 | 66.94 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.104 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | -48.983 | 0.1 | air |  |
| 3 | 33.6 | 3.35 | 1.48749 / 70.2 | element 2 |
| 4 | -68 | d4 | air |  |
| 5 | -19.92 | 1.5 | 1.883 / 40.8 | element 3 |
| 6 | 19.92 | 2.91 | 1.76182 / 26.5 | element 4 |
| 7 | -287.519 | 0.64 | air |  |
| 8 | 33 | 2 | 1.51823 / 59 | element 5 |
| 9 | 392.42 | 1.59 | air |  |
| 10 | 23.537 | 1.5 | 1.84666 / 23.8 | element 6 |
| 11 | 16 | 3.57 | 1.58636 | element 7 |
| 12 | -19.904 | 1.3 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | -123.609 | 2.6 | 1.58547 / 29.9 | element 8, asphere |
| 15 | -32.594 | 3.6 | air |  |
| 16 | -10.663 | 1.5 | 1.72916 / 54.7 | element 9 |
| 17 | -174.303 | d17 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 5.2537E-05 | -1.8561E-08 | 0 |
| 14 | 0 | 8.0546E-05 | -1.5656E-07 | 5.9799E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.01 | mm | 0.156 | printed | Example 4, TABLE 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.86 | mm | 0.23406 | printed | Example 4, TABLE 4 in text.md |
| f_2 | focal length | position 2 | 69.98 | mm | 0.28 | printed | Example 4, TABLE 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 29.71 | mm | 0.41988 | printed | Example 4, TABLE 4 in text.md |
| f_3 | focal length | position 3 | 135 | mm | 0.54 | printed | Example 4, TABLE 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 66.94 | mm | 0.81 | printed | Example 4, TABLE 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
