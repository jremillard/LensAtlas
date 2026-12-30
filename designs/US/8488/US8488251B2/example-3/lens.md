# Zoom lens, 10 elements, 4.13 to 56.21 mm, f/2.88 to 6

- lens: US8488251B2/example-3
- source: US8488251B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.13 to 56.21
- f_number: 2.88 to 6
- half_field_deg: 36.24 to 3.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the zoom lens". It has 10 elements and 3 aspheric surfaces. The focal length is 4.13 to
56.21 mm at f/2.88 to 6, with a half field of 36.24 to 3.56 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.13 | 2.88 | 36.24 | 0.71 | 25.85 | 2.86 | 5.61 | 2.38 |
| 2 | 5.68 | 3.01 | 32 | 1.37 | 16.58 | 3.24 | 4.46 | 4.66 |
| 3 | 19.67 | 4.13 | 10.38 | 15.59 | 3.07 | 4.84 | 5.79 | 12.1 |
| 4 | 56.21 | 6 | 3.56 | 30.92 | 2.74 | 6.03 | 22.2 | 2.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.277 | 1 | 1.94595 / 18 | element 1 |
| 2 | 23.727 | 2.8 | 1.883 / 40.8 | element 2 |
| 3 | 133.434 | d3 | air |  |
| 4 | 62.92 | 0.6 | 1.85135 / 40.1 | element 3 |
| 5 | 7.437 | 4.11 | air | asphere |
| 6 | -21.883 | 0.6 | 1.5168 / 64.2 | element 4 |
| 7 | 13.179 | 0.3 | air |  |
| 8 | 11.709 | 1.93 | 1.94595 / 18 | element 5 |
| 9 | 26.079 | d9 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 9.984 | 2.1 | 1.59201 / 67 | element 6, asphere |
| 12 | 11.375 | 0.8 | 1.94595 / 18 | element 7 |
| 13 | 7.727 | 3.57 | 1.65844 / 50.9 | element 8 |
| 14 | -19.364 | d14 | air | asphere |
| 15 | 9.476 | 1.4 | 1.92286 / 20.9 | element 9 |
| 16 | 6.882 | d16 | air |  |
| 17 | 11.108 | 2.56 | 1.48749 / 70.4 | element 10 |
| 18 | -589.321 | d18 | air |  |
| 19 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0.129368 | -1.88809E-05 | 4.74092E-07 | 0 |
| 11 | -0.212053 | -1.33629E-04 | 2.87874E-07 | -1.88648E-08 |
| 14 | -1.10715 | 4.87229E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.13 | mm | 0.0165 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.91 | mm | 0.0156 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 36.24 deg, position 1 | 3.1 | mm | 0.062 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 5.68 | mm | 0.0227 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.18 | mm | 0.0247 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 19.67 | mm | 0.0787 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 13.63 | mm | 0.0545 | printed | lens table of Example 3 in text.md |
| f_4 | focal length | position 4 | 56.21 | mm | 0.225 | printed | lens table of Example 3 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 3.79 | mm | 0.0281 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 2.58387). The
  patent means something else, or the number was misread.
