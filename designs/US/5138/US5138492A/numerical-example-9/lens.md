# Video lens, 10 elements, 1 to 5.7 mm, f/1.8 to 2.6

- lens: US5138492A/numerical-example-9
- source: US5138492A
- example: Numerical Example 9 in text.md
- type: video lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.7
- f_number: 1.8 to 2.6
- half_field_deg: 27.9 to 5.3
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Canon Kabushiki Kaisha from the patent "Rear-focus type zoom lens suppressing
fluctuation of aberration". It has 10 elements and 2 aspheric surfaces. The focal length is 1 to 5.7
mm at f/1.8 to 2.6, with a half field of 27.9 to 5.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.8 | 27.9 | 0.15 | 1.87 | 0.83 | 0.553518 |
| 2 | 3.01 | not given | not given | 1.3 | 0.72 | 0.35 | 1.037788 |
| 3 | 5.7 | 2.6 | 5.3 | 1.79 | 0.23 | 0.83 | 0.5474047 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.8982 | 0.1405 | 1.80518 / 25.4 | element 1 |
| 2 | 2.8504 | 0.5785 | 1.60311 / 60.7 | element 2 |
| 3 | -11.1889 | 0.0331 | air |  |
| 4 | 2.3667 | 0.3554 | 1.804 / 46.6 | element 3 |
| 5 | 7.1765 | d5 | air |  |
| 6 | 11.918 | 0.0826 | 1.883 / 40.8 | element 4 |
| 7 | 0.8058 | 0.3705 | air |  |
| 8 | -1.2237 | 0.0826 | 1.51742 / 52.4 | element 5 |
| 9 | 1.2237 | 0.281 | 1.84666 / 23.8 | element 6 |
| 10 | -173.157 | d10 | air |  |
| 11 | infinity | 0.2 | air | stop |
| 12 | 1.6567 | 0.4793 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -9.0234 | d13 | air |  |
| 14 | 2.5048 | 0.0826 | 1.84666 / 23.8 | element 8 |
| 15 | 1.0645 | 0.0462 | air |  |
| 16 | 1.2669 | 0.6198 | 1.58313 / 59.4 | element 9 |
| 17 | -2.1958 | 0.8264 | air | asphere |
| 18 | infinity | 1.0744 | 1.51633 / 64.1 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -5.2154E-02 | 1.7118E-03 | -1.4258E-02 |
| 17 | 0 | -1.5148E-02 | 3.4412E-02 | -1.8104E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical Example 9 in text.md |
| f_2 | focal length | position 2 | 3.01 | mm | 0.012 | printed | Numerical Example 9 in text.md |
| f_3 | focal length | position 3 | 5.7 | mm | 0.0228 | printed | Numerical Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 3.028). The
  printed focal lengths are rounded or belong to slightly other spaces.
- The patent gives the lens scaled to the shortest focal length 1; the numbers are entered as mm.
- In the text the indices from N7 on stand one line too high, at the space in front of their lens (a
  plane stop with an index, for example). They are moved to the lens behind it, as in numerical
  example 4, where the lines are right.
- B, C and D are the aspheric terms of 4th, 6th and 8th order; R_0 is the radius at the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
