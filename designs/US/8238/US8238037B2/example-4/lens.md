# Zoom lens, 10 elements, 5.15 to 25.3 mm, f/2.88 to 5.14

- lens: US8238037B2/example-4
- source: US8238037B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 25.3
- f_number: 2.88 to 5.14
- half_field_deg: 36.94 to 8.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Image pickup apparatus having zoom lens". It
has 10 elements and 2 aspheric surfaces. The focal length is 5.15 to 25.3 mm at f/2.88 to 5.14, with
a half field of 36.94 to 8.71 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d11 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 2.88 | 36.94 | 0.54 | 14 | 5.1 | 3.32 |
| 2 | 15.15 | 4.39 | 14.34 | 9.67 | 2.07 | 10.71 | 6.38 |
| 3 | 25.3 | 5.14 | 8.71 | 16.72 | 0.78 | 18.05 | 2.75 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.484 | 1.1 | 1.84666 / 23.9 | element 1 |
| 2 | 17.456 | 3.7 | 1.7725 / 49.6 | element 2 |
| 3 | 94.999 | d3 | air |  |
| 4 | 23.36 | 0.8 | 1.883 / 40.8 | element 3 |
| 5 | 7.975 | 2 | air |  |
| 6 | 29.815 | 0.8 | 1.883 / 40.8 | element 4 |
| 7 | 7.279 | 2.5 | air |  |
| 8 | -36.049 | 0.8 | 1.70154 / 41.2 | element 5 |
| 9 | 43.357 | 0.58 | air |  |
| 10 | 14.511 | 1.6 | 1.92286 / 18.9 | element 6 |
| 11 | 110.9 | d11 | air |  |
| 12 | 8.082 | 2 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -34.575 | 2.01 | air | asphere |
| 14 | infinity | 1.67 | air | stop |
| 15 | -13.537 | 0.6 | 1.84666 / 23.9 | element 8 |
| 16 | 11.671 | 0.1 | air |  |
| 17 | 22.475 | 1.8 | 1.804 / 46.6 | element 9 |
| 18 | -8.649 | d18 | air |  |
| 19 | 10.694 | 1.31 | 1.51742 / 52.4 | element 10 |
| 20 | 22.25 | d20 | air |  |
| 21 | infinity | 1.94 | 1.51633 / 64.1 |  |
| 22 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -2.39986 | 7.41739E-04 | 1.38513E-05 | 2.0876E-06 | -3.31775E-08 |
| 13 | -75.9546 | 3.9986E-04 | 3.09417E-05 | 1.68894E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.61 | mm | 0.0264 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 15.15 | mm | 0.0606 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.66 | mm | 0.0386 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 25.3 | mm | 0.101 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.03 | mm | 0.0241 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 6.05987). The
  patent means something else, or the number was misread.
