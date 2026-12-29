# Zoom lens, 13 elements, 1 to 19.89 mm, f/1.65 to 3.69

- lens: US5847882A/example-11
- source: US5847882A
- example: Example 11, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 19.89
- f_number: 1.65 to 3.69
- half_field_deg: 31.1 to 1.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focusing zoom lens". It has 13 elements
and one aspheric surface. The focal length is 1 to 19.89 mm at f/1.65 to 3.69, with a half field of
31.1 to 1.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 31.1 | 0.22 | 6.7 | 0.55 | 3.05 | 1.246631 |
| 2 | 7.73 | not given | not given | 5.22 | 1.7 | 2.27 | 1.34 | 1.244931 |
| 3 | 19.89 | 3.69 | 1.75 | 6.63 | 0.3 | 0.58 | 3.03 | 1.227454 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.881 | 0.3 | 1.846659 / 23.8 | element 1 |
| 2 | 7.848 | 0.03 | air |  |
| 3 | 8.343 | 0.91 | 1.603112 / 60.7 | element 2 |
| 4 | -32.225 | 0.04 | air |  |
| 5 | 5.734 | 0.71 | 1.603112 / 60.7 | element 3 |
| 6 | 17.103 | d6 | air |  |
| 7 | 8.558 | 0.15 | 1.882997 / 40.8 | element 4 |
| 8 | 1.523 | 0.53 | air |  |
| 9 | -2.005 | 0.15 | 1.804 / 46.6 | element 5 |
| 10 | 5.668 | 0.21 | air |  |
| 11 | 5.729 | 0.44 | 1.846659 / 23.8 | element 6 |
| 12 | -5.729 | d12 | air |  |
| 13 | infinity | 0.32 | air | stop |
| 14 | 149.67 | 0.62 | 1.719995 / 50.3 | element 7 |
| 15 | -4.474 | 0.05 | air |  |
| 16 | 5.631 | 1.21 | 1.696797 / 55.5 | element 8 |
| 17 | -2.54 | 0.17 | 1.846659 / 23.8 | element 9 |
| 18 | -8.708 | d18 | air |  |
| 19 | -3.121 | 0.49 | 1.846659 / 23.8 | element 10 |
| 20 | -1.891 | 0.15 | 1.603112 / 60.7 | element 11 |
| 21 | 5.793 | d21 | air |  |
| 22 | 3.776 | 0.15 | 1.846659 / 23.8 | element 12 |
| 23 | 1.791 | 1.33 | 1.583126 / 59.4 | element 13 |
| 24 | -2.525 | 0.49 | air | asphere |
| 25 | infinity | 0.91 | 1.51633 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 24 | -0.425591 | 1.61244E-02 | -1.58627E-03 | -1.44598E-03 | 4.93025E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 7.73 | mm | 0.0309 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 19.89 | mm | 0.0796 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 20.0038). The
  patent means something else, or the number was misread.
