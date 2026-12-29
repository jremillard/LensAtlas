# Zoom lens, 7 elements, 28.382 to 54.882 mm, f/4.1 to 8

- lens: US5633760A/embodiment-4
- source: US5633760A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.382 to 54.882
- f_number: 4.1 to 8
- half_field_deg: 37.85 to 22.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 7 elements and 2 aspheric
surfaces. The focal length is 28.382 to 54.882 mm at f/4.1 to 8, with a half field of 37.85 to 22.05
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
| 1 | 28.3824 | 4.1 | 37.85 | 13.4545 | 6.782926 |
| 2 | 40.1879 | not given | not given | 7.3318 | 20.90228 |
| 3 | 54.8818 | 8 | 22.05 | 3.3907 | 38.476179 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -56.0299 | 1.2558 | 1.7424 / 49.4 | element 1 |
| 2 | 33.1394 | 3.0767 | air | asphere |
| 3 | 18.7164 | 3.2651 | 1.61293 / 37 | element 2 |
| 4 | -27.0709 | 0.6907 | air |  |
| 5 | -14.7089 | 2.386 | 1.72342 / 37.9 | element 3 |
| 6 | 13.1072 | 3.1395 | 1.51823 / 59 | element 4 |
| 7 | -18.8904 | 0.1256 | air |  |
| 8 | 33.7094 | 2.5116 | 1.5168 / 64.1 | element 5 |
| 9 | -16.6435 | 1.507 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -28.9901 | 3.3907 | 1.7424 / 49.4 | element 6, asphere |
| 12 | -19.7606 | 4.5837 | air |  |
| 13 | -10.4588 | 1.2558 | 1.6228 / 57 | element 7 |
| 14 | -86.9874 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 5.262 | 3.574E-05 | -3.046E-07 | 8.006E-09 | -7.801E-11 |
| 11 | 0.998 | 3.507E-05 | 2.243E-07 | -2.217E-09 | 4.325E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.3824 | mm | 0.114 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 40.1879 | mm | 0.161 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 54.8818 | mm | 0.22 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
