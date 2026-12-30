# Zoom lens, 14 elements, 28.8 to 68.8 mm, f/2.88

- lens: US12669687B2/example-3
- source: US12669687B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 68.8
- f_number: 2.88
- half_field_deg: 34.92 to 17.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus including the
same". It has 14 elements and 4 aspheric surfaces. The focal length is 28.8 to 68.8 mm at f/2.88,
with a half field of 34.92 to 17.46 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d9 | d16 | d21 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 2.88 | 34.92 | 0.85 | 18.11 | 6.55 | 7.69 | 7.19 | 13 |
| 2 | 50 | 2.88 | 23.26 | 14.97 | 6.72 | 3.38 | 4.67 | 10.21 | 25.41 |
| 3 | 68.8 | 2.88 | 17.46 | 23.52 | 2 | 2 | 2.88 | 12 | 34.89 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.09 | 7.4 | 1.497 / 81.5 | element 1 |
| 2 | -803.3 | d2 | air |  |
| 3 | 121.485 | 1.8 | 1.59522 / 67.7 | element 2 |
| 4 | 22.418 | 8.77 | air |  |
| 5 | -134.878 | 1.5 | 1.6134 / 44.3 | element 3 |
| 6 | 26.095 | 4.63 | 2.001 / 29.1 | element 4 |
| 7 | 103.97 | 4.45 | air |  |
| 8 | -39.791 | 1.3 | 1.53775 / 74.7 | element 5 |
| 9 | -136.339 | d9 | air |  |
| 10 | infinity | 1.8 | air | stop |
| 11 | 31.872 | 3.21 | 1.59522 / 67.7 | element 6 |
| 12 | 95.837 | 2.8 | air |  |
| 13 | 74.28 | 3.64 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -111.093 | 3.73 | air | asphere |
| 15 | -28.556 | 1.33 | 1.77047 / 29.7 | element 8 |
| 16 | -84.332 | d16 | air |  |
| 17 | 58.568 | 5.63 | 1.58313 / 59.4 | element 9, asphere |
| 18 | -37.26 | 0.78 | air | asphere |
| 19 | 1434.05 | 1.4 | 1.85478 / 24.8 | element 10 |
| 20 | 75.53 | 7.14 | 1.59522 / 67.7 | element 11 |
| 21 | -29.651 | d21 | air |  |
| 22 | 139.647 | 1 | 1.7847 / 26.3 | element 12 |
| 23 | 27.157 | d23 | air |  |
| 24 | -3733.823 | 1.6 | 1.755 / 52.3 | element 13 |
| 25 | 29.164 | 5.85 | 1.92286 / 20.9 | element 14 |
| 26 | 204.217 | d26 | air |  |
| 27 | infinity | 2 | 1.544 / 66.3 |  |
| 28 | infinity | 1.09 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | 0 | -5.32077E-06 | 7.65017E-09 | -4.96809E-11 | 1.19886E-12 | 0 |
| 14 | 0 | -4.15343E-06 | 2.86367E-08 | -2.46191E-10 | 1.83092E-12 | 0 |
| 17 | 0 | -7.75733E-06 | 7.82802E-08 | -5.6865E-11 | -5.97309E-15 | 2.47205E-15 |
| 18 | 0 | 1.98553E-05 | 5.79944E-08 | 4.9293E-11 | -1.42165E-13 | 2.87702E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 15.39 | mm | 0.0616 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 34.92 deg, position 1 | 21.64 | mm | 0.433 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 27.8 | mm | 0.111 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 68.8 | mm | 0.275 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 37.28 | mm | 0.149 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 19.1801). The
  patent means something else, or the number was misread.
