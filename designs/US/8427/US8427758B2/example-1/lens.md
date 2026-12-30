# Zoom lens, 7 elements, 4.32 to 24.95 mm, f/2.57 to 6.59

- lens: US8427758B2/example-1
- source: US8427758B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.32 to 24.95
- f_number: 2.57 to 6.59
- half_field_deg: 47.4 to 8.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 7 elements and 8 aspheric surfaces. The focal length is 4.32 to 24.95 mm at f/2.57 to
6.59, with a half field of 47.4 to 8.49 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 4.32 | 2.57 | 47.395 | 17.75 | 1.51 | 2.3 | 4.71 |
| 2 | 11.79 | 3.92 | 17.66 | 4.06 | 4.85 | 5.43 | 6.01 |
| 3 | 24.95 | 6.59 | 8.49 | 0.5 | 10.81 | 11.49 | 3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 283.133 | 0.45 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 4.463 | 1.3 | air | asphere |
| 3 | 8.45 | 2 | 1.63493 / 23.9 | element 2 |
| 4 | 31.322 | d4 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 4.583 | 1.99 | 1.7432 / 49.34 | element 3, asphere |
| 7 | 35.623 | 0.35 | 1.68893 / 31.07 | element 4 |
| 8 | 3.996 | 0.51 | air |  |
| 9 | 5.959 | 1.27 | 1.497 / 81.54 | element 5, asphere |
| 10 | -13.883 | d10 | air | asphere |
| 11 | -157.605 | 0.5 | 1.53071 / 55.69 | element 6 |
| 12 | 9.935 | d12 | air | asphere |
| 13 | 69.552 | 1.8 | 1.53071 / 55.69 | element 7 |
| 14 | -10.363 | d14 | air | asphere |
| 15 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.84901E-05 | -8.33023E-06 | 1.22648E-07 | -6.728E-10 |
| 2 | -0.761 | 3.77706E-04 | -4.12051E-06 | -3.43048E-07 | 0 |
| 4 | 0 | 2.30604E-05 | 6.44907E-06 | -6.85607E-07 | 1.46814E-08 |
| 6 | -0.373 | 2.47927E-04 | -5.02956E-06 | 9.20528E-07 | 0 |
| 9 | -0.859 | -8.57863E-04 | 4.63418E-05 | 0 | 0 |
| 10 | 0 | -2.74028E-04 | 1.38205E-05 | 5.74087E-06 | 0 |
| 12 | 0 | 8.27027E-04 | -3.68947E-05 | 0 | 0 |
| 14 | 0 | 1.45508E-04 | 2.20566E-06 | 4.67234E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.32 | mm | 0.0173 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.11 | mm | 0.0244 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 47.395 deg, position 1 | 3.84 | mm | 0.0768 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 11.79 | mm | 0.0472 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.4 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 24.95 | mm | 0.0998 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.38 | mm | 0.0175 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 3.36686). The
  patent means something else, or the number was misread.
