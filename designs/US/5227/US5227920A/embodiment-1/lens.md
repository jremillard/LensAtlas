# Zoom lens, 6 elements, 39 to 63.102 mm, f/4 to 6.47

- lens: US5227920A/embodiment-1
- source: US5227920A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 63.102
- f_number: 4 to 6.47
- half_field_deg: 28.35 to 18.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 6 elements and one aspheric
surface. The focal length is 39 to 63.102 mm at f/4 to 6.47, with a half field of 28.35 to 18.85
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
| 1 | 39.0003 | 4 | 28.35 | 9.6422 | 14.603325 |
| 2 | 50.0008 | not given | not given | 5.9755 | 26.043984 |
| 3 | 63.1015 | 6.47 | 18.85 | 3.2766 | 39.66937 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.033 | 1.8 | 1.713 / 53.9 | element 1 |
| 2 | 29.125 | 1.7 | air |  |
| 3 | -14.454 | 1.3 | 1.744 / 45 | element 2 |
| 4 | 14.454 | 4 | 1.5186 / 69.9 | element 3 |
| 5 | -12.206 | 1 | air |  |
| 6 | 33.099 | 2 | 1.5168 / 64.1 | element 4 |
| 7 | -33.099 | d7 | air |  |
| 8 | -30.944 | 2.1 | 1.7495 / 35 | element 5, asphere |
| 9 | -16.691 | 3 | air |  |
| 10 | -9.504 | 1.2 | 1.713 / 53.9 | element 6 |
| 11 | -60.319 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1 | 4.357E-05 | 7.315E-07 | -7.453E-09 | 1.202E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.0003 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50.0008 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 63.1015 | mm | 0.252 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts the aperture stop immediately after the first lens group, which ends at
  surface 7. The space there changes. It does not say at what distance, so surface 8 next to it is
  used.
