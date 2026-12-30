# Zoom lens, 8 elements, 1 to 2 mm, f/2.79 to 4

- lens: US6903878B2/example-1
- source: US6903878B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2
- f_number: 2.79 to 4
- half_field_deg: 33.7 to 18.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
8 elements and 3 aspheric surfaces. The focal length is 1 to 2 mm at f/2.79 to 4, with a half field
of 33.7 to 18.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.79 | 33.7 | 1.15 | 0.63 | 0.69 | 0.67 | 0.159973 |
| 2 | 1.44 | not given | not given | 0.51 | 0.42 | 1.45 | 0.51 | 0.165566 |
| 3 | 2 | 4 | 18.45 | 0.34 | 0.02 | 2.28 | 0.35 | 0.156292 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.625 | 0.21 | 1.6747 / 54.9 | element 1 |
| 2 | 1.025 | 0.19 | air | asphere |
| 3 | 3.345 | 0.1 | 1.72825 / 28.5 | element 2 |
| 4 | 1.369 | 0.16 | air |  |
| 5 | 1.608 | 0.24 | 1.84666 / 23.8 | element 3 |
| 6 | 7.128 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 1.053 | 0.38 | 1.6935 / 53.2 | element 4, asphere |
| 9 | -4.113 | 0.03 | air |  |
| 10 | -1.721 | 0.14 | 1.51633 / 64.1 | element 5 |
| 11 | 1.016 | 0.13 | air |  |
| 12 | 8.778 | 0.08 | 1.84666 / 23.8 | element 6 |
| 13 | 0.986 | 0.35 | 1.772499 / 49.6 | element 7 |
| 14 | -1.696 | d14 | air |  |
| 15 | 2.569 | 0.25 | 1.58313 / 59.5 | element 8, asphere |
| 16 | -15.873 | d16 | air |  |
| 17 | infinity | 0.48 | 1.51633 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.008E-01 | -4.56168E-02 | -4.64309E-02 | -4.34339E-02 |
| 8 | 0 | -4.0405E-02 | 1.18055E-02 | 0 | 0 |
| 15 | 0 | -4.50357E-02 | 8.94264E-02 | -1.68278E-01 | 1.26814E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 1.44 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 2 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 1.4304). The
  patent means something else, or the number was misread.
