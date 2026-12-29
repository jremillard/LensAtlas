# Zoom lens, 7 elements, 28.381 to 54.878 mm, f/4 to 7.8

- lens: US5633760A/embodiment-13
- source: US5633760A
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.381 to 54.878
- f_number: 4 to 7.8
- half_field_deg: 38.25 to 21.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 7 elements and 3 aspheric
surfaces. The focal length is 28.381 to 54.878 mm at f/4 to 7.8, with a half field of 38.25 to 21.9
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
| 1 | 28.3809 | 4 | 38.25 | 10.7184 | 6.765201 |
| 2 | 40.1857 | not given | not given | 6.0346 | 19.198598 |
| 3 | 54.878 | 7.8 | 21.9 | 3.0198 | 34.673216 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -375.6894 | 1.3814 | 1.7424 / 49.4 | element 1, asphere |
| 2 | 20.677 | 0.7535 | air | asphere |
| 3 | 41.0394 | 2.5116 | 1.7552 / 27.6 | element 2 |
| 4 | -20.6383 | 0.3139 | air |  |
| 5 | -15.6404 | 1.2558 | 1.80384 / 33.9 | element 3 |
| 6 | 16.1584 | 3.1395 | 1.48749 / 70.2 | element 4 |
| 7 | -15.6051 | 1.8837 | air |  |
| 8 | 99.9455 | 3.3907 | 1.5186 / 70.1 | element 5 |
| 9 | -10.8218 | 1.507 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -64.1056 | 3.3907 | 1.7424 / 49.4 | element 6, asphere |
| 12 | -56.8272 | 6.6557 | air |  |
| 13 | -9.7163 | 1.2558 | 1.62041 / 60.3 | element 7 |
| 14 | -38.7667 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -100 | 7.634E-05 | -5.937E-07 | -7.162E-09 | 1.393E-10 |
| 2 | 8.927 | 1.441E-04 | -1.408E-08 | -2.213E-08 | -1.571E-10 |
| 11 | -6.38 | 4.378E-05 | 2.181E-07 | 7.409E-10 | 2.559E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.3809 | mm | 0.114 | printed | lens table of Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 40.1857 | mm | 0.161 | printed | lens table of Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 54.878 | mm | 0.22 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
