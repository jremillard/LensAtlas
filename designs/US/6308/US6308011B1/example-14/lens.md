# Zoom lens, 8 elements, 1 to 2.5 mm, f/2.83 to 4

- lens: US6308011B1/example-14
- source: US6308011B1
- example: Example 14, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.5
- f_number: 2.83 to 4
- half_field_deg: 36.92 to 16.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographic apparatus having
the same". It has 8 elements and one aspheric surface. The focal length is 1 to 2.5 mm at f/2.83 to
4, with a half field of 36.92 to 16.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d18 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.83 | 36.925 | 3.12 | 0.4 | 0.418112 |
| 2 | 2.09 | not given | not given | 0.66 | 1.46 | 0.678105 |
| 3 | 2.5 | 4 | 16.7 | 0.27 | 1.91 | 0.795308 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.1672 | 0.1252 | 1.7725 / 49.6 | element 1 |
| 2 | 1.8793 | 0.526 | air |  |
| 3 | 61.2771 | 0.2004 | 1.6779 / 55.3 | element 2, asphere |
| 4 | 2.4636 | 0.0751 | air |  |
| 5 | 3.0536 | 0.3006 | 1.84666 / 23.8 | element 3 |
| 6 | 5.9656 | d6 | air |  |
| 7 | infinity | 0.2505 | air | stop |
| 8 | 1.0229 | 0.4008 | 1.834 / 37.2 | element 4 |
| 9 | -65.7096 | 0.2004 | air |  |
| 10 | -1.6603 | 0.1252 | 1.80518 / 25.4 | element 5 |
| 11 | 0.9872 | 0.1252 | air |  |
| 12 | 3.3823 | 0.3757 | 1.7725 / 49.6 | element 6 |
| 13 | -1.644 | d13 | air |  |
| 14 | 6.2086 | 0.1252 | 1.84666 / 23.8 | element 7 |
| 15 | 4.5716 | 0.4509 | 1.48749 / 70.2 | element 8 |
| 16 | -2.5107 | 0.2505 | air |  |
| 17 | infinity | 0.8767 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A8 |
|---|---|---|---|
| 3 | -0.0730444 | 1.11469E-02 | 3.6093E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 14 in text.md |
| f_2 | focal length | position 2 | 2.09 | mm | 0.00836 | printed | lens table of Example 14 in text.md |
| f_3 | focal length | position 3 | 2.5 | mm | 0.051 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
