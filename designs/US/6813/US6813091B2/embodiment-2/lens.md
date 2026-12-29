# Zoom lens, 8 elements, 1 to 2 mm, f/2.8 to 4.3

- lens: US6813091B2/embodiment-2
- source: US6813091B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2
- f_number: 2.8 to 4.3
- half_field_deg: 29.2 to 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and photographing apparatus
having the same". It has 8 elements and one aspheric surface. The focal length is 1 to 2 mm at f/2.8
to 4.3, with a half field of 29.2 to 15.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.8 | 29.2 | 1.66 | 0.82 | 0.55 | 0.138725 |
| 2 | 1.41 | not given | not given | 1.13 | 1.7 | 0.19 | 0.148398 |
| 3 | 2 | 4.3 | 15.6 | 0.57 | 2.37 | 0.09 | 0.148505 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.288 | 0.18 | 1.772499 / 49.6 | element 1 |
| 2 | -7.981 | 0.03 | air |  |
| 3 | 3.762 | 0.09 | 1.719995 / 50.2 | element 2 |
| 4 | 0.833 | 0.33 | air |  |
| 5 | -17.355 | 0.08 | 1.531717 / 48.8 | element 3 |
| 6 | 2.279 | 0.03 | air |  |
| 7 | 1.19 | 0.22 | 1.84666 / 23.9 | element 4 |
| 8 | 2.143 | d8 | air |  |
| 9 | infinity | 0.12 | air | stop |
| 10 | 0.704 | 0.33 | 1.7433 / 49.3 | element 5, asphere |
| 11 | 4.237 | 0.08 | 1.761821 / 26.5 | element 6 |
| 12 | 0.631 | 0.12 | air |  |
| 13 | 2.227 | 0.27 | 1.772499 / 49.6 | element 7 |
| 14 | -2.94 | d14 | air |  |
| 15 | 2.923 | 0.22 | 1.603112 / 60.6 | element 8 |
| 16 | -10.087 | d16 | air |  |
| 17 | infinity | 0.37 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | -0.0400112 | -1.3112E-01 | -7.96954E-02 | -6.50977E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 1.41 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 2 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
