# Zoom lens, 5 elements, 5.93 to 11.35 mm

- lens: US7139132B2/embodiment-5
- source: US7139132B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.93 to 11.35
- f_number: not given
- half_field_deg: 29.5 to 16.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the same". It has 5 elements and 3 aspheric surfaces. The focal length is 5.93 to 11.35 mm,
with a half field of 29.5 to 16.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 5.93 | not given | 29.5 | 10.05 | 2.25 | 5.32 | 0.425144 |
| 2 | 8.42 | not given | not given | 5.26 | 4.18 | 5.69 | 0.435489 |
| 3 | 11.35 | not given | 16.45 | 1.87 | 4.62 | 7.55 | 0.443852 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.653 | 1.2 | 1.85 / 40.1 | element 1 |
| 2 | 3.885 | 1.45 | air | asphere |
| 3 | 8.129 | 1.5 | 2.0033 / 28.3 | element 2 |
| 4 | 40.496 | d4 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | 3.289 | 2.3 | 1.48749 / 70.2 | element 3, asphere |
| 7 | -13.772 | 0.2 | air |  |
| 8 | 14.24 | 0.9 | 1.8331 / 23.9 | element 4 |
| 9 | 4.634 | d9 | air | asphere |
| 10 | 145.438 | 1.3 | 1.48749 / 70.2 | element 5 |
| 11 | -17.455 | d11 | air |  |
| 12 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.09577 | 2.70515E-03 | -7.40449E-05 | 2.20971E-06 | -4.78643E-08 |
| 6 | -0.29931 | -4.08483E-04 | 4.81758E-05 | -1.81425E-05 | 7.96952E-07 |
| 9 | 0 | 3.98465E-03 | 1.15012E-03 | -2.5351E-04 | 5.47141E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.93 | mm | 0.0237 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 8.42 | mm | 0.0337 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 11.35 | mm | 0.0454 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
