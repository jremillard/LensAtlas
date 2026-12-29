# Zoom lens, 10 elements, 5 to 9.5 mm, f/2.76 to 2.9

- lens: US6452729B2/example-7
- source: US6452729B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5 to 9.5
- f_number: 2.76 to 2.9
- half_field_deg: 35.1 to 19.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd from the patent "Taking lens device". It has 10 elements and 5
aspheric surfaces. The focal length is 5 to 9.5 mm at f/2.76 to 2.9, with a half field of 35.1 to
19.5 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5 | 2.76 | 35.1 | 11.986 | 1.045 | 0.8 | 1.198269 |
| 2 | 9.5 | 2.9 | 19.5 | 3.972 | 1.15 | 5.637 | 1.195756 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.526 | 1.2 | 1.85 / 40.04 | element 1 |
| 2 | 4.966 | 3.289 | air |  |
| 3 | -15.064 | 0.8 | 1.522 / 52.2 | element 2, asphere |
| 4 | 20.985 | 0.8 | air | asphere |
| 5 | 16.377 | 1.5 | 1.84666 / 23.82 | element 3 |
| 6 | 1576.442 | d6 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 11.299 | 2.254 | 1.7545 / 51.57 | element 4 |
| 9 | -51.353 | 0.1 | air |  |
| 10 | 5.715 | 3 | 1.651 / 55.78 | element 5 |
| 11 | -57.046 | 0.01 | 1.514 / 42.83 | element 6 |
| 12 | -57.048 | 0.7 | 1.84666 / 23.82 | element 7 |
| 13 | 5.798 | 1.217 | air |  |
| 14 | -37.341 | 1.5 | 1.5834 / 30.23 | element 8, asphere |
| 15 | -11.592 | d15 | air | asphere |
| 16 | -6.249 | 1 | 1.84666 / 23.82 | element 9 |
| 17 | -10.713 | d17 | air | asphere |
| 18 | 15.021 | 1.8 | 1.7433 / 49.22 | element 10 |
| 19 | -34.378 | 0.7 | air |  |
| 20 | infinity | 2 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.3649E-03 | -7.8501E-05 | 2.1685E-06 |
| 4 | 0 | 8.4258E-04 | -7.6339E-05 | 1.6125E-06 |
| 14 | 0 | 8.2563E-04 | 2.5862E-04 | -1.1693E-05 |
| 15 | 0 | 3.4902E-03 | 3.2802E-04 | 1.1504E-05 |
| 17 | 0 | -6.1849E-04 | -2.3169E-05 | 5.2843E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| ih_1 | image height of the chief ray, magnitude | 35.1 deg, position 1 | 0.7 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 9.5 | mm | 0.051 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 3.35387). The
  patent means something else, or the number was misread.
