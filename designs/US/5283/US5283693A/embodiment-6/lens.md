# Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 5.6

- lens: US5283693A/embodiment-6
- source: US5283693A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 4.6 to 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 4
elements and 8 aspheric surfaces. The focal length is 36 to 68 mm at f/4.6 to 5.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 36 | 4.6 | not given | 24.338 | 49.330118 |
| 2 | 49.5 | 5.2 | not given | 12.853 | 60.625944 |
| 3 | 68 | 5.6 | not given | 4.5 | 76.1432 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.412 | 1.5 | 1.78831 / 47.32 | element 1, asphere |
| 2 | 17.385 | 6 | air | asphere |
| 3 | -398.031 | 4.8 | 1.75 / 25.14 | element 2, asphere |
| 4 | -61.602 | d4 | air | asphere |
| 5 | 13.648 | 6.7 | 1.48749 / 70.44 | element 3, asphere |
| 6 | -103.927 | 6.2 | air | asphere |
| 7 | -22.503 | 5.8 | 1.8335 / 21 | element 4, asphere |
| 8 | -43.231 | d8 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.0109E-05 | 1.3635E-07 | 1.1051E-09 | 4.3942E-14 | -5.1481E-14 |
| 2 | 0 | 8.3021E-06 | 3.3585E-07 | 2.998E-09 | 2.6751E-11 | 2.3205E-13 |
| 3 | 0 | -6.8916E-05 | -1.2267E-07 | 1.6135E-09 | 1.2568E-11 | 7.2978E-14 |
| 4 | 0 | -6.3114E-05 | -8.7244E-08 | 1.4728E-10 | 2.0899E-12 | -1.7228E-14 |
| 5 | 0 | -1.689E-06 | 1.9098E-07 | -1.1329E-09 | 9.346E-12 | 4.1743E-14 |
| 6 | 0 | 2.4647E-05 | 1.2879E-07 | 4.5128E-10 | -1.1513E-11 | 5.6075E-14 |
| 7 | 0 | 1.6088E-05 | -1.3611E-07 | -2.3345E-09 | -2.692E-11 | -2.9101E-13 |
| 8 | 0 | 5.2549E-05 | 1.9383E-07 | -9.1899E-10 | -4.3772E-12 | 1.0395E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
