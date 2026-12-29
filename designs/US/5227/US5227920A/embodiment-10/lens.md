# Zoom lens, 6 elements, 39.001 to 63.1 mm, f/4.11 to 6.64

- lens: US5227920A/embodiment-10
- source: US5227920A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.001 to 63.1
- f_number: 4.11 to 6.64
- half_field_deg: 28.3 to 18.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 6 elements and one aspheric
surface. The focal length is 39.001 to 63.1 mm at f/4.11 to 6.64, with a half field of 28.3 to 18.85
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 8. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 39.001 | 4.11 | 28.3 | 10.5689 | 14.007552 |
| 2 | 49.9992 | not given | not given | 6.903 | 25.449352 |
| 3 | 63.1 | 6.64 | 18.85 | 4.204 | 39.080204 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.495 | 2 | 1.61272 / 58.5 | element 1 |
| 2 | 44.225 | 1.2 | air |  |
| 3 | -15.587 | 1.2 | 1.80454 / 39.6 | element 2 |
| 4 | 15.587 | 4.3 | 1.51823 / 59 | element 3 |
| 5 | -13.242 | 0.1 | air |  |
| 6 | 206.972 | 2.3 | 1.80411 / 46.5 | element 4 |
| 7 | -28.299 | d7 | air |  |
| 8 | -22.785 | 2.1 | 1.81474 / 37 | element 5, asphere |
| 9 | -16.134 | 3.6 | air |  |
| 10 | -9.851 | 1.2 | 1.77279 / 49.4 | element 6 |
| 11 | -36.468 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1 | 2.748E-05 | 5.416E-07 | -1.523E-09 | 4.006E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.001 | mm | 0.156 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 49.9992 | mm | 0.2 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 63.1 | mm | 0.252 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts the aperture stop immediately after the first lens group, which ends at
  surface 7. The space there changes. It does not say at what distance, so surface 8 next to it is
  used.
