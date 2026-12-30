# Zoom lens, 12 elements, 1 to 20.11 mm, f/1.65 to 3.5

- lens: US7312932B2/embodiment-2
- source: US7312932B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 20.11
- f_number: 1.65 to 3.5
- half_field_deg: 28 to 1.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the same". It has 12 elements and 2 aspheric surfaces. The focal length is 1 to 20.11 mm at
f/1.65 to 3.5, with a half field of 28 to 1.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d18 | d23 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28 | 0.17 | 8.63 | 4.52 | 0.91 | 0.169902 |
| 2 | 8.31 | not given | not given | 7.15 | 1.65 | 3.23 | 2.2 | 0.178668 |
| 3 | 20.11 | 3.5 | 1.5 | 8.48 | 0.32 | 4.51 | 0.91 | 0.165648 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.376 | 0.39 | 1.84666 / 23.9 | element 1 |
| 2 | 8.937 | 0.26 | air |  |
| 3 | 13.255 | 0.92 | 1.43387 / 95.1 | element 2 |
| 4 | -30.689 | 0.04 | air |  |
| 5 | 6.736 | 0.99 | 1.603112 / 60.6 | element 3 |
| 6 | 35.677 | d6 | air |  |
| 7 | 10.687 | 0.16 | 2.0033 / 28.3 | element 4 |
| 8 | 1.632 | 0.63 | air |  |
| 9 | -4.082 | 0.14 | 1.772499 / 49.6 | element 5 |
| 10 | 31.587 | 0.07 | air |  |
| 11 | 3.679 | 0.68 | 1.84666 / 23.9 | element 6 |
| 12 | -3.105 | 0.12 | 1.804 / 46.6 | element 7 |
| 13 | 19.623 | d13 | air |  |
| 14 | infinity | 1.59 | air | stop |
| 15 | -5.329 | 0.18 | 1.696797 / 55.5 | element 8 |
| 16 | -21.77 | 0.29 | air |  |
| 17 | 11.762 | 0.71 | 1.583126 / 59.4 | element 9, asphere |
| 18 | -5.198 | d18 | air |  |
| 19 | 5.75 | 0.57 | 1.583126 / 59.4 | element 10, asphere |
| 20 | -25.489 | 0.27 | air |  |
| 21 | 11.211 | 0.18 | 1.84666 / 23.9 | element 11 |
| 22 | 3.927 | 0.87 | 1.48749 / 70.2 | element 12 |
| 23 | -7.44 | d23 | air |  |
| 24 | infinity | 0.28 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.9 | air |  |
| 26 | infinity | 0.24 | 1.55 / 60 |  |
| 27 | infinity | 0.28 | 1.52 / 69 |  |
| 28 | infinity | 3.54 | 1.58913 / 61.2 |  |
| 29 | infinity | 0.14 | 1.51633 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 17 | 19.4379 | -3.81411E-03 | -9.99124E-05 | 2.43876E-05 | -1.61899E-05 | 1.80718E-06 |
| 19 | -1.62724 | -5.03929E-04 | 2.06087E-05 | -2.10942E-06 | 1.96652E-07 | -1.14479E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 8.31 | mm | 0.0332 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 20.11 | mm | 0.0804 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 20.2412). The
  patent means something else, or the number was misread.
