# Zoom lens, 6 elements, 39 to 68 mm, f/4.09 to 7.13

- lens: US5227920A/embodiment-11
- source: US5227920A
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 68
- f_number: 4.09 to 7.13
- half_field_deg: 28.4 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 6 elements and one aspheric
surface. The focal length is 39 to 68 mm at f/4.09 to 7.13, with a half field of 28.4 to 17.5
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
| 1 | 39.0002 | 4.09 | 28.4 | 12.2358 | 12.911638 |
| 2 | 50.0005 | not given | not given | 8.4224 | 23.913998 |
| 3 | 68.0003 | 7.13 | 17.5 | 4.8437 | 41.91845 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.141 | 2 | 1.54814 / 45.9 | element 1 |
| 2 | 49.596 | 1.45 | air |  |
| 3 | -13.789 | 1.2 | 1.79631 / 40.9 | element 2 |
| 4 | 16.887 | 4.3 | 1.5168 / 64.1 | element 3 |
| 5 | -11.932 | 0.1 | air |  |
| 6 | 44.929 | 2.3 | 1.51823 / 59 | element 4 |
| 7 | -24.795 | d7 | air |  |
| 8 | -29.709 | 2.1 | 1.81474 / 37 | element 5, asphere |
| 9 | -18.512 | 3.6 | air |  |
| 10 | -9.681 | 1.2 | 1.6968 / 55.6 | element 6 |
| 11 | -53.162 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1 | 3.456E-05 | 9.885E-07 | -1.326E-08 | 1.499E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.0002 | mm | 0.156 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 50.0005 | mm | 0.2 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 68.0003 | mm | 0.272 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts the aperture stop immediately after the first lens group, which ends at
  surface 7. The space there changes. It does not say at what distance, so surface 8 next to it is
  used.
