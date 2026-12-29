# Zoom lens, 6 elements, 36 to 68.001 mm, f/4.1 to 7.74

- lens: US5227920A/embodiment-12
- source: US5227920A
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68.001
- f_number: 4.1 to 7.74
- half_field_deg: 30.4 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 6 elements and one aspheric
surface. The focal length is 36 to 68.001 mm at f/4.1 to 7.74, with a half field of 30.4 to 17.7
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
| 1 | 36.0001 | 4.1 | 30.4 | 13.209 | 10.179752 |
| 2 | 50.0002 | not given | not given | 7.749 | 24.718649 |
| 3 | 68.0006 | 7.74 | 17.7 | 4.0325 | 43.411662 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.424 | 2 | 1.60342 / 38 | element 1 |
| 2 | 29.87 | 2 | air |  |
| 3 | -13.961 | 1.2 | 1.79631 / 40.9 | element 2 |
| 4 | 17.019 | 4.3 | 1.5168 / 64.1 | element 3 |
| 5 | -11.539 | 1 | air |  |
| 6 | 24.938 | 2.3 | 1.5186 / 69.9 | element 4 |
| 7 | -37.713 | d7 | air |  |
| 8 | -28.05 | 2.6 | 1.81474 / 37 | element 5, asphere |
| 9 | -17.613 | 3.6 | air |  |
| 10 | -9.898 | 1.2 | 1.6968 / 55.6 | element 6 |
| 11 | -57.061 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1 | 2.711E-05 | 7.873E-07 | -9.386E-09 | 1.025E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0001 | mm | 0.144 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 50.0002 | mm | 0.2 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 68.0006 | mm | 0.272 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts the aperture stop immediately after the first lens group, which ends at
  surface 7. The space there changes. It does not say at what distance, so surface 8 next to it is
  used.
