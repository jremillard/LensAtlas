# Zoom lens, 6 elements, 39.3 to 87.3 mm, f/3.7 to 6.9

- lens: US5424870A/embodiment-3
- source: US5424870A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 87.3
- f_number: 3.7 to 6.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 6
elements and 8 aspheric surfaces. The focal length is 39.3 to 87.3 mm at f/3.7 to 6.9. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 39.3 | 3.7 | not given | 1.8 | 12.455 | 9.291451 |
| 2 | 58.6 | 4.7 | not given | 6.8 | 7.669 | 21.38422 |
| 3 | 87.3 | 6.9 | not given | 9.8 | 4 | 39.826 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.456 | 3.1 | 1.5168 / 64.2 | element 1 |
| 2 | -225.805 | 2.3 | air | asphere |
| 3 | -18.117 | 2.2 | 1.7569 / 31.79 | element 2, asphere |
| 4 | -20.147 | d4 | air | asphere |
| 5 | -22.272 | 3.3 | 1.8335 / 21 | element 3, asphere |
| 6 | -69.648 | 5 | air |  |
| 7 | 47.02 | 2.801 | 1.56567 / 43.02 | element 4 |
| 8 | -15.765 | d8 | air | asphere |
| 9 | -17.815 | 1.5 | 1.6516 / 58.6 | element 5, asphere |
| 10 | 62.355 | 2.1 | air | asphere |
| 11 | -309.052 | 2 | 1.74 / 28.26 | element 6, asphere |
| 12 | -819.947 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.17292 | -1.2518E-05 | -8.8289E-08 | -2.4904E-09 | 0 | 0 |
| 3 | 0.8719 | -3.7898E-06 | -9.8504E-08 | 1.1012E-10 | 0 | 0 |
| 4 | 0 | -2.63E-05 | -5.9444E-08 | 6.4113E-10 | 0 | 0 |
| 5 | 2.0305 | -4.244E-06 | 2.0298E-07 | -5.637E-09 | 2.7E-17 | 0 |
| 8 | -2.0297 | -1.5153E-05 | 1.3949E-07 | 2.6837E-09 | -1.2116E-11 | -4.9386E-13 |
| 9 | -1.030098 | -1.8018E-06 | 2.201E-07 | 3.5334E-09 | -1.1493E-10 | 5.3816E-13 |
| 10 | -14.709 | -2.0087E-05 | 4.1365E-07 | -5.1571E-10 | -1.6393E-11 | 6.5682E-14 |
| 11 | -0.87314 | -9.0389E-06 | 1.1654E-07 | 3.6328E-10 | -2.1757E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 58.6 | mm | 0.234 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 87.3 | mm | 0.349 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 58.3651) and `f_3` (calculated 86.8757). The
  patent means something else, or the number was misread.
