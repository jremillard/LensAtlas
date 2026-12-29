# Zoom lens, 6 elements, 39 to 63.099 mm, f/4.1 to 6.63

- lens: US5227920A/embodiment-8
- source: US5227920A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 63.099
- f_number: 4.1 to 6.63
- half_field_deg: 28.35 to 18.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 6 elements and one aspheric
surface. The focal length is 39 to 63.099 mm at f/4.1 to 6.63, with a half field of 28.35 to 18.85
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
| 1 | 39.0002 | 4.1 | 28.35 | 10.395 | 13.983543 |
| 2 | 50.0021 | not given | not given | 6.728 | 25.422111 |
| 3 | 63.0985 | 6.63 | 18.85 | 4.03 | 39.036484 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.823 | 2 | 1.6228 / 57 | element 1 |
| 2 | 34.4 | 1.45 | air |  |
| 3 | -14.361 | 1.2 | 1.744 / 45 | element 2 |
| 4 | 14.361 | 4.3 | 1.5186 / 69.9 | element 3 |
| 5 | -12.556 | 0.1 | air |  |
| 6 | 46.841 | 2.3 | 1.56883 / 56.1 | element 4 |
| 7 | -28.975 | d7 | air |  |
| 8 | -22.324 | 2.1 | 1.81474 / 37 | element 5, asphere |
| 9 | -16.019 | 3.6 | air |  |
| 10 | -9.505 | 1.2 | 1.6968 / 55.6 | element 6 |
| 11 | -41.707 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1 | 3.011E-05 | 5.877E-07 | -2.123E-09 | 5.879E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.0002 | mm | 0.156 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 50.0021 | mm | 0.2 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 63.0985 | mm | 0.252 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts the aperture stop immediately after the first lens group, which ends at
  surface 7. The space there changes. It does not say at what distance, so surface 8 next to it is
  used.
