# Zoom lens, 6 elements, 6 to 17.82 mm, f/2.65 to 5.05

- lens: US7307795B2/example-3
- source: US7307795B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 17.82
- f_number: 2.65 to 5.05
- half_field_deg: 30.6 to 11.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 6 elements and 3 aspheric surfaces. The focal length is 6 to 17.82 mm at f/2.65 to
5.05, with a half field of 30.6 to 11.25 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.65 | 30.6 | 8.72 | 3.91 | 2.38 | 1.005654 |
| 2 | 15.07 | not given | not given | 1.54 | 13.71 | 0.94 | 0.99272 |
| 3 | 17.82 | 5.05 | 11.25 | 0.72 | 16.19 | 0.82 | 0.990074 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.441 | 1.2 | 1.882997 / 40.8 | element 1, asphere |
| 2 | 3.777 | 1.3 | air | asphere |
| 3 | 5.769 | 1.8 | 1.84666 / 23.9 | element 2 |
| 4 | 9.5 | d4 | air |  |
| 5 | infinity | -0.45 | air | stop |
| 6 | 3.917 | 1.8 | 1.882997 / 40.8 | element 3, asphere |
| 7 | 102.584 | 0.6 | 1.805181 / 25.4 | element 4 |
| 8 | 3.188 | 0.6 | air |  |
| 9 | 11.097 | 1.2 | 1.696797 / 55.5 | element 5 |
| 10 | -15.021 | d10 | air |  |
| 11 | 19.734 | 1.3 | 1.696797 / 55.5 | element 6 |
| 12 | -56.534 | d12 | air |  |
| 13 | infinity | 1.9 | 1.51633 / 64.1 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -4.7213E-04 | 1.36909E-05 | -1.60809E-07 |
| 2 | -1.30721 | 1.37255E-03 | 1.84274E-05 | 1.09018E-06 |
| 6 | -0.329927 | -3.17633E-05 | -1.88218E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 15.07 | mm | 0.0603 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 17.82 | mm | 0.0713 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
