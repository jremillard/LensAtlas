# Zoom lens, 6 elements, 24 to 51 mm, f/4.3 to 9.14

- lens: US6384986B1/example-11
- source: US6384986B1
- example: Example 11, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24 to 51
- f_number: 4.3 to 9.14
- half_field_deg: 35.7 to 18.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 6 elements and 3 aspheric surfaces. The focal length is 24 to 51 mm at f/4.3 to 9.14,
with a half field of 35.7 to 18.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 24 | 4.3 | 35.7 | 6.11 | 5.996209 |
| 2 | 32.1 | not given | not given | 3.57 | 13.362796 |
| 3 | 51 | 9.14 | 18.7 | 0.75 | 30.746753 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.219 | 1.2 | 1.581439 / 40.8 | element 1 |
| 2 | 13.571 | 1.27 | air |  |
| 3 | -14.868 | 0.9 | 1.84666 / 23.8 | element 2 |
| 4 | -40.303 | 0.9 | air |  |
| 5 | infinity | 1.15 | air | stop |
| 6 | -60.171 | 1.3 | 1.5247 / 56.2 | element 3, asphere |
| 7 | -170.146 | 0.3 | air |  |
| 8 | 20.055 | 2.65 | 1.522494 / 59.8 | element 4 |
| 9 | -9.17 | d9 | air |  |
| 10 | -36.514 | 1.85 | 1.5247 / 56.2 | element 5, asphere |
| 11 | -34.22 | 4.95 | air | asphere |
| 12 | -7.533 | 1.1 | 1.712995 / 53.9 | element 6 |
| 13 | -27.829 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -4.38512E-04 | -6.90752E-06 | 1.17444E-08 | -8.86181E-09 | 0 |
| 10 | 0 | 1.52858E-04 | 6.30021E-07 | 2.69504E-07 | -1.03726E-08 | 1.19202E-10 |
| 11 | 0 | -9.30986E-06 | 2.89676E-06 | -6.32871E-09 | -9.44449E-10 | 7.62569E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24 | mm | 0.096 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 32.1 | mm | 0.128 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 51 | mm | 0.204 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
