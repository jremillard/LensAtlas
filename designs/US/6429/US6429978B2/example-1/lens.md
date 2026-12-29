# Zoom lens, 7 elements, 24.61 to 115.91 mm, f/5.7 to 12.5

- lens: US6429978B2/example-1
- source: US6429978B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.61 to 115.91
- f_number: 5.7 to 12.5
- half_field_deg: 35.05 to 8.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus incorporating
the same". It has 7 elements and 2 aspheric surfaces. The focal length is 24.61 to 115.91 mm at
f/5.7 to 12.5, with a half field of 35.05 to 8.45 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d7 | d11 | d14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.61 | 5.7 | 35.05 | 0.5 | 0.67 | 1.8 | 11.12 | 5.00686 |
| 2 | 53.41 | not given | not given | 1.17 | 2.46 | 6.2 | 4.94 | 24.4474 |
| 3 | 115.91 | 12.5 | 8.45 | 4.6 | 4.95 | 7.97 | 0.68 | 69.18398 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.153 | 1.8 | 1.517417 / 52.4 | element 1 |
| 2 | 20.182 | 0.92 | air |  |
| 3 | -21.339 | 0.7 | 1.84666 / 23.9 | element 2 |
| 4 | 843.303 | d4 | air |  |
| 5 | 29.055 | 2.2 | 1.592701 / 35.3 | element 3 |
| 6 | -23.991 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -8.608 | 1.3 | 1.48749 / 70.2 | element 4 |
| 9 | -14.68 | 0.85 | air |  |
| 10 | 33.77 | 3.2 | 1.48749 / 70.2 | element 5 |
| 11 | -10.39 | d11 | air | asphere |
| 12 | -9.137 | 0.05 | 1.52421 / 51.4 | element 6, asphere |
| 13 | -12.196 | 1.5 | 1.696797 / 55.5 | element 7 |
| 14 | -438.425 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.170015 | 1.71792E-04 | 1.41692E-06 | -2.57341E-08 | 4.58596E-10 |
| 12 | -1.76958 | -4.78996E-06 | 1.77733E-06 | -3.73138E-08 | 2.01449E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.61 | mm | 0.0984 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 53.41 | mm | 0.214 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 115.91 | mm | 0.464 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
