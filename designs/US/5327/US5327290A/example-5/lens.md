# Zoom lens, 4 elements, 39.3 to 86.6 mm, f/3.6 to 8.2

- lens: US5327290A/example-5
- source: US5327290A
- example: Example 5, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 86.6
- f_number: 3.6 to 8.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 4 elements and 5 aspheric surfaces. The focal length is 39.3 to 86.6 mm at f/3.6 to 8.2. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 39.3 | 3.6 | not given | 6.125 | 23.057 | 9.353593 |
| 2 | 58.5 | 5.4 | not given | 6.65 | 18.139 | 25.046652 |
| 3 | 86.6 | 8.2 | not given | 7.625 | 14.5 | 49.796941 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -38.976 | 1.8 | 1.5168 / 64.2 | element 1, asphere |
| 2 | -14.992 | 1 | air |  |
| 3 | -16.054 | 1 | 1.77551 / 37.9 | element 2 |
| 4 | 290.287 | d4 | air | asphere |
| 5 | 26.802 | 4.5 | 1.5168 / 64.2 | element 3 |
| 6 | -14.117 | 2 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | -13.611 | 1.044 | 1.7495 / 50 | element 4, asphere |
| 9 | -138.027 | d9 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1 | -8.858E-05 | -2.1947E-07 | -2.1425E-08 | 8.104E-10 | -1.1824E-11 |
| 4 | 0 | 1.2252E-05 | 7.219E-09 | -2.1386E-09 | -2.8989E-12 | -2.6437E-14 |
| 6 | -0.31919 | 3.3088E-05 | 1.6942E-07 | -1.785E-10 | 2.2719E-13 | 3.5169E-14 |
| 8 | 0.0019 | 2.9143E-05 | -7.079E-08 | -3.3869E-10 | -2.1763E-12 | -7.7879E-14 |
| 9 | -0.06922 | 4.0781E-06 | 3.2352E-08 | -8.7018E-10 | 1.7369E-12 | 1.848E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 58.5 | mm | 0.234 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 86.6 | mm | 0.346 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
