# Zoom lens, 7 elements, 4.5 to 7.8 mm, f/3.24 to 3.09

- lens: US6721106B2/example-9
- source: US6721106B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.5 to 7.8
- f_number: 3.24 to 3.09
- half_field_deg: 38.2 to 23.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 7 elements and 5
aspheric surfaces. The focal length is 4.5 to 7.8 mm at f/3.24 to 3.09, with a half field of 38.2 to
23.95 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.5 | 3.24 | 38.2 | 3 | 11.453 | 1.898 | 1.201349 |
| 2 | 7.8 | 3.09 | 23.95 | 8.5 | 2.003 | 5.848 | 1.199473 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.24 | 1.2 | 1.7545 / 51.57 | element 1 |
| 2 | 5.872 | d2 | air |  |
| 3 | 8.946 | 1 | 1.62112 / 57.62 | element 2, asphere |
| 4 | 4.431 | 2.156 | air | asphere |
| 5 | 7.067 | 2 | 1.84666 / 23.82 | element 3 |
| 6 | 9.677 | d6 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 5.559 | 1.675 | 1.57965 / 60.49 | element 4, asphere |
| 9 | 13.046 | 0.1 | air |  |
| 10 | 6.192 | 2.5 | 1.48749 / 70.44 | element 5 |
| 11 | -11.918 | 0.203 | air |  |
| 12 | -14.208 | 3.421 | 1.7985 / 22.6 | element 6 |
| 13 | 21.481 | 0.78 | air | asphere |
| 14 | 14.579 | 4 | 1.7545 / 51.57 | element 7 |
| 15 | 12.388 | d15 | air | asphere |
| 16 | infinity | 2 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.3577E-03 | -1.0949E-04 | 3.7797E-06 |
| 4 | 0 | 6.5141E-04 | -1.8413E-04 | 3.4984E-06 |
| 8 | 0 | -3.0607E-04 | -1.2679E-05 | -6.65E-07 |
| 13 | 0 | 2.8699E-03 | 2.9442E-06 | 1.4242E-05 |
| 15 | 0 | -7.3341E-04 | 1.4643E-04 | -3.61E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.2 deg, position 1 | 0.7 | mm | 0.051 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 7.8 | mm | 0.051 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 3.34876). The
  patent means something else, or the number was misread.
