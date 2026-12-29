# Zoom lens, 6 elements, 1 to 2.94 mm, f/2.85 to 5.45

- lens: US6934092B1/example-5
- source: US6934092B1
- example: Example 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.94
- f_number: 2.85 to 5.45
- half_field_deg: 33.1 to 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
the same". It has 6 elements and 2 aspheric surfaces. The focal length is 1 to 2.94 mm at f/2.85 to
5.45, with a half field of 33.1 to 12.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.85 | 33.1 | 2.49 | 1.98 | 0.53 | 0.943057 |
| 2 | 2.51 | not given | not given | 0.43 | 0.57 | 1.85 | 0.943872 |
| 3 | 2.94 | 5.45 | 12.5 | 0.38 | 0.29 | 2.22 | 0.942512 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.652 | 0.27 | 1.719995 / 50.2 | element 1 |
| 2 | 1.31 | 0.34 | air |  |
| 3 | 3.511 | 0.21 | 1.693501 / 53.2 | element 2 |
| 4 | 1.332 | 0.55 | air | asphere |
| 5 | 1.876 | 0.4 | 1.84666 / 23.8 | element 3 |
| 6 | 2.795 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 1.187 | 0.67 | 1.583126 / 59.4 | element 4, asphere |
| 9 | -6.02 | 0.08 | air |  |
| 10 | 4.554 | 0.32 | 1.84666 / 23.8 | element 5 |
| 11 | 1.058 | 0.15 | air |  |
| 12 | 2.733 | 0.4 | 1.806098 / 40.9 | element 6 |
| 13 | -6.454 | d13 | air |  |
| 14 | infinity | 0.82 | 1.51633 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.0222 | 1.54317E-02 | 9.68593E-03 | -9.33659E-03 | -6.59126E-03 |
| 8 | -1.83735 | 7.05969E-02 | -2.75995E-02 | 3.18968E-02 | -1.80873E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 2.51 | mm | 0.01 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 2.94 | mm | 0.0118 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
