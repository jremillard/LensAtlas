# Zoom lens, 11 elements, 1 to 6 mm, f/1.85 to 2.08

- lens: US6094312A/lens-table-15
- source: US6094312A
- example: Lens table 15, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 6
- f_number: 1.85 to 2.08
- half_field_deg: 30.85 to 5.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focusing zoom lens". It has 11 elements
and one aspheric surface. The focal length is 1 to 6 mm at f/1.85 to 2.08, with a half field of
30.85 to 5.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d16 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.85 | 0.2 | 2.35 | 0.33 | 0.84 | 0.536 |
| 2 | 3.87 | not given | not given | 1.79 | 0.76 | 0.8 | 0.37 | 0.530408 |
| 3 | 6 | 2.08 | 5.7 | 2.24 | 0.3 | 0.59 | 0.57 | 0.543846 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.85 | 0.28 | 1.846659 / 23.8 | element 1 |
| 2 | 3.656 | 1.36 | 1.603112 / 60.7 | element 2 |
| 3 | -165.992 | 0.04 | air |  |
| 4 | 3.005 | 0.74 | 1.603112 / 60.7 | element 3 |
| 5 | 7.3 | d5 | air |  |
| 6 | 7.031 | 0.12 | 1.806098 / 41 | element 4 |
| 7 | 0.994 | 0.46 | air |  |
| 8 | -2.861 | 0.12 | 1.806098 / 41 | element 5 |
| 9 | 2.026 | 0.21 | air |  |
| 10 | 2.259 | 0.44 | 1.846659 / 23.8 | element 6 |
| 11 | 38.408 | d11 | air |  |
| 12 | infinity | 0.27 | air | stop |
| 13 | 2.089 | 0.73 | 1.583126 / 59.4 | element 7, asphere |
| 14 | -1.995 | d14 | air |  |
| 15 | -4.166 | 0.2 | 1.806098 / 41 | element 8 |
| 16 | 2.611 | d16 | air |  |
| 17 | 3.368 | 0.49 | 1.51633 / 64.2 | element 9 |
| 18 | -2.981 | 0.04 | air |  |
| 19 | 2.034 | 0.15 | 1.846659 / 23.8 | element 10 |
| 20 | 1.16 | 0.61 | 1.48749 / 70.2 | element 11 |
| 21 | -5.416 | 0.49 | air |  |
| 22 | infinity | 1.05 | 1.51633 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 |
|---|---|---|---|---|---|
| 13 | -1.659 | -4.141E-02 | -1.082E-02 | 1.125E-02 | -1.238E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Lens table 15 in text.md |
| f_2 | focal length | position 2 | 3.87 | mm | 0.0155 | printed | lens table of Lens table 15 in text.md |
| f_3 | focal length | position 3 | 6 | mm | 0.051 | printed | lens table of Lens table 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 3.8521). The
  patent means something else, or the number was misread.
