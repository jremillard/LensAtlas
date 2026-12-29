# Zoom lens, 7 elements, 28.382 to 54.88 mm, f/4.1 to 8

- lens: US5633760A/embodiment-5
- source: US5633760A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.382 to 54.88
- f_number: 4.1 to 8
- half_field_deg: 38.25 to 22.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 7 elements and 2 aspheric
surfaces. The focal length is 28.382 to 54.88 mm at f/4.1 to 8, with a half field of 38.25 to 22.15
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d14 |
|---|---|---|---|---|---|
| 1 | 28.3819 | 4.1 | 38.25 | 14.4189 | 6.784876 |
| 2 | 40.1869 | not given | not given | 7.7096 | 21.665618 |
| 3 | 54.8805 | 8 | 22.15 | 3.3908 | 40.187625 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -74.8662 | 1.507 | 1.7424 / 49.4 | element 1 |
| 2 | 35.7972 | 4.5209 | air | asphere |
| 3 | 22.5756 | 4.6465 | 1.6727 / 32.2 | element 2 |
| 4 | -40.4158 | 0.8163 | air |  |
| 5 | -15.4795 | 1.7581 | 1.72342 / 37.9 | element 3 |
| 6 | 14.2133 | 3.2651 | 1.5168 / 64.1 | element 4 |
| 7 | -17.7787 | 0.1256 | air |  |
| 8 | 31.1862 | 2.6372 | 1.48749 / 70.5 | element 5 |
| 9 | -17.2774 | 1.5069 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -29.4068 | 3.3907 | 1.7424 / 49.4 | element 6, asphere |
| 12 | -19.0991 | 4.2697 | air |  |
| 13 | -10.8762 | 1.2558 | 1.62041 / 60.1 | element 7 |
| 14 | -113.4903 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 5.554 | 2.429E-05 | -1.231E-07 | 2.4E-09 | -1.356E-11 |
| 11 | 1.522 | 3.224E-05 | 1.738E-07 | -1.907E-09 | 3.314E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.3819 | mm | 0.114 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 40.1869 | mm | 0.161 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 54.8805 | mm | 0.22 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
