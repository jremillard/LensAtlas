# Zoom lens, 9 elements, 39 to 135 mm, f/4.6 to 11.5

- lens: US5969880A/example-2
- source: US5969880A
- example: Example 2, TABLE 2 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 135
- f_number: 4.6 to 11.5
- half_field_deg: 28.4 to 9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 9
elements and 2 aspheric surfaces. The focal length is 39 to 135 mm at f/4.6 to 11.5, with a half
field of 28.4 to 9 degrees. The table gives 3 positions.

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
| 1 | 39 | 4.6 | 28.4 | 2.13 | 14.66 | 10.07 |
| 2 | 69.9 | 7.2 | 16.7 | 9.85 | 8.33 | 29.45 |
| 3 | 135 | 11.5 | 9 | 18.63 | 3.22 | 65.16 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.434 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | -36.338 | 0.1 | air |  |
| 3 | 45.392 | 3.22 | 1.48749 / 70.2 | element 2 |
| 4 | -45.392 | d4 | air |  |
| 5 | -18.075 | 1.5 | 1.883 / 40.8 | element 3 |
| 6 | 33.467 | 0.2 | air |  |
| 7 | 19.425 | 2.2 | 1.834 / 37.2 | element 4 |
| 8 | 10.59 | 4 | 1.68893 / 31.1 | element 5 |
| 9 | -45.756 | 1.53 | air |  |
| 10 | 28.142 | 2 | 1.84666 / 23.8 | element 6 |
| 11 | 14.75 | 3.6 | 1.66625 | element 7 |
| 12 | -22.786 | 1 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | -43.507 | 2.95 | 1.58547 / 29.9 | element 8, asphere |
| 15 | -22.619 | 3.25 | air |  |
| 16 | -10.574 | 1.5 | 1.6968 / 55.5 | element 9 |
| 17 | -353.285 | d17 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 3.3482E-05 | 0 | 0 |
| 14 | 0 | 7.5727E-05 | 1.4211E-07 | 3.5816E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Example 2, TABLE 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 10.07 | mm | 0.234 | printed | Example 2, TABLE 2 in text.md |
| f_2 | focal length | position 2 | 69.9 | mm | 0.28 | printed | Example 2, TABLE 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 29.45 | mm | 0.4194 | printed | Example 2, TABLE 2 in text.md |
| f_3 | focal length | position 3 | 135 | mm | 0.54 | printed | Example 2, TABLE 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 65.16 | mm | 0.81 | printed | Example 2, TABLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last back focal length is printed as 66.16. Used here: 65.16; the table gives 65.23, and the
  other two back focal lengths follow as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
