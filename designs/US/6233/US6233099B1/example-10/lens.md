# Zoom lens, 5 elements, 6.06 to 18.01 mm, f/2.85 to 5.26

- lens: US6233099B1/example-10
- source: US6233099B1
- example: Example 10, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.06 to 18.01
- f_number: 2.85 to 5.26
- half_field_deg: 27.85 to 10.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 5 elements and one aspheric surface. The focal length is 6.06 to 18.01 mm at f/2.85 to
5.26, with a half field of 27.85 to 10.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 6.06 | 2.85 | 27.85 | 12.71 | 2.8 | 6.22 | 0.850044 |
| 2 | 11.49 | not given | not given | 3.92 | 1.56 | 11.39 | 0.855644 |
| 3 | 18.01 | 5.26 | 10.1 | 0.8 | 0.8 | 17.12 | 0.831268 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -161.459 | 1.3 | 1.738266 / 50.7 | element 1 |
| 2 | 5.716 | 0.91 | air |  |
| 3 | 8.211 | 1.8 | 1.848578 / 24.3 | element 2, asphere |
| 4 | 13 | d4 | air |  |
| 5 | 5.717 | 2.2 | 1.624997 / 58.8 | element 3 |
| 6 | -45.271 | 0.8 | air |  |
| 7 | infinity | 1.2 | air | stop |
| 8 | -6.178 | 1.5 | 1.846659 / 23.8 | element 4 |
| 9 | -22.53 | d9 | air |  |
| 10 | 9.008 | 2.5 | 1.583126 / 59.4 | element 5 |
| 11 | -25 | d11 | air | asphere |
| 12 | infinity | 3 | 1.51633 / 64.2 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.62463E-04 | 1.0608E-05 | 9.71387E-08 | -1.5262E-09 |
| 11 | 0 | 1.4367E-03 | -1.76772E-04 | 4.9357E-05 | -4.16761E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.06 | mm | 0.0242 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 11.49 | mm | 0.046 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 18.01 | mm | 0.072 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Added after a second look at the text: the aspheric terms that the first reading had lost (surface
  3: A4, A6, A8, A10).
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
