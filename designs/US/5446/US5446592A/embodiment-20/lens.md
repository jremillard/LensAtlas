# Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 5.65

- lens: US5446592A/embodiment-20
- source: US5446592A
- example: Embodiment 20, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 4.6 to 5.65
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 4
elements and 6 aspheric surfaces. The focal length is 36 to 68 mm at f/4.6 to 5.65. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 36 | 4.6 | not given | 22.031 | 48.021181 |
| 2 | 49.5 | 5.2 | not given | 11.882 | 59.228601 |
| 3 | 68 | 5.65 | not given | 4.5 | 74.625998 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -311.598 | 1.5 | 1.7425 / 52.47 | element 1, asphere |
| 2 | 21.373 | 5.796 | air |  |
| 3 | -252.776 | 4.189 | 1.75 / 25.14 | element 2, asphere |
| 4 | -62.013 | d4 | air | asphere |
| 5 | 17.652 | 6.964 | 1.5817 / 69.75 | element 3, asphere |
| 6 | -93.631 | 5.45 | air | asphere |
| 7 | -104.206 | 5.8 | 1.8335 / 21 | element 4 |
| 8 | 143.361 | d8 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 3.2261E-05 | -1.7384E-07 | 3.4093E-09 | -2.5439E-11 | 9.5957E-14 |
| 3 | 0 | -1.1918E-04 | -3.0837E-07 | -3.6626E-09 | -3.2097E-11 | -1.5496E-14 |
| 4 | 0 | -9.242E-05 | -6.355E-08 | -3.1442E-09 | -2.8788E-12 | 1.4181E-13 |
| 5 | 0 | -2.0468E-05 | 3.1399E-08 | -2.227E-09 | 9.0776E-12 | -3.5883E-14 |
| 6 | 0 | -2.1932E-05 | -7.2202E-08 | 5.4981E-11 | -1.1269E-11 | 4.8293E-14 |
| 8 | 0 | 5.4424E-05 | 1.7441E-07 | 3.5623E-10 | -8.4395E-13 | 3.8732E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 20 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Embodiment 20 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 20 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
