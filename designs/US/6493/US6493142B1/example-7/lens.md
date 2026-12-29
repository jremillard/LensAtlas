# Zoom lens, 8 elements, 30.85 to 87.51 mm, f/4.6 to 10.1

- lens: US6493142B1/example-7
- source: US6493142B1
- example: Example 7, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.85 to 87.51
- f_number: 4.6 to 10.1
- half_field_deg: 29.3 to 11.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
it". It has 8 elements and one aspheric surface. The focal length is 30.85 to 87.51 mm at f/4.6 to
10.1, with a half field of 29.3 to 11.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d16 |
|---|---|---|---|---|---|
| 1 | 30.85 | 4.6 | 29.3 | 10.73 | 7.092173 |
| 2 | 62.03 | not given | not given | 4 | 33.292868 |
| 3 | 87.51 | 10.1 | 11.2 | 2.07 | 54.607442 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.624 | 1.59 | 1.517417 / 52.4 | element 1 |
| 2 | 76.282 | 0.65 | air |  |
| 3 | -18.918 | 1.5 | 1.772499 / 49.6 | element 2 |
| 4 | 17.721 | 0.56 | air |  |
| 5 | 510.668 | 2.63 | 1.568832 / 56.3 | element 3 |
| 6 | -17.073 | 0.2 | air |  |
| 7 | 82.404 | 2.1 | 1.51633 / 64.2 | element 4 |
| 8 | -15.085 | 0.9 | 1.834 / 37.2 | element 5 |
| 9 | -31.508 | 1.02 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 59.883 | 2.2 | 1.48749 / 70.2 | element 6 |
| 12 | -15.155 | d12 | air |  |
| 13 | -152.914 | 2.36 | 1.58306 / 30.2 | element 7, asphere |
| 14 | -45.472 | 4.68 | air |  |
| 15 | -9.138 | 1.2 | 1.712995 / 53.8 | element 8 |
| 16 | -58.471 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 9.10933E-05 | 3.2038E-07 | 7.55474E-09 | -9.34064E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.85 | mm | 0.123 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 62.03 | mm | 0.248 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 87.51 | mm | 0.35 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
