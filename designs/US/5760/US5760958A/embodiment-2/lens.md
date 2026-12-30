# Zoom lens, 6 elements, 39.001 to 78 mm, f/3.84 to 7.68

- lens: US5760958A/embodiment-2
- source: US5760958A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.001 to 78
- f_number: 3.84 to 7.68
- half_field_deg: 28.26 to 15.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens with antivibration function". It
has 6 elements and one aspheric surface. The focal length is 39.001 to 78 mm at f/3.84 to 7.68, with
a half field of 28.26 to 15.46 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 39.0012 | 3.84 | 28.26 | 14.0363 | 10.581633 |
| 2 | 55.0018 | not given | not given | 7.5383 | 27.268662 |
| 3 | 77.9996 | 7.68 | 15.455 | 2.8683 | 51.250786 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.583 | 2.2 | 1.72 / 50.2 | element 1 |
| 2 | 32.92 | 1.7 | air |  |
| 3 | -16.653 | 1.3 | 1.744 / 45 | element 2 |
| 4 | 14.589 | 5 | 1.5186 / 69.9 | element 3 |
| 5 | -17.054 | 0.3 | air |  |
| 6 | 50.065 | 2.2 | 1.51835 / 60.3 | element 4 |
| 7 | -21.143 | 1.2 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -38.606 | 2.9 | 1.81474 / 37 | element 5, asphere |
| 10 | -21.052 | 3.7 | air |  |
| 11 | -11.437 | 1.4 | 1.7335 / 51.1 | element 6 |
| 12 | -75.218 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 2.326E-05 | 4.102E-07 | 3.652E-09 | 3.18E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.0012 | mm | 0.156 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 55.0018 | mm | 0.22 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 77.9996 | mm | 0.312 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
