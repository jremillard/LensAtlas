# Zoom lens, 7 elements, 28.381 to 54.881 mm, f/4.1 to 8.1

- lens: US5633760A/embodiment-18
- source: US5633760A
- example: Embodiment 18, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.381 to 54.881
- f_number: 4.1 to 8.1
- half_field_deg: 38.25 to 21.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 7 elements and 3 aspheric
surfaces. The focal length is 28.381 to 54.881 mm at f/4.1 to 8.1, with a half field of 38.25 to
21.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 28.3815 | 4.1 | 38.25 | 10.2098 | 7.146428 |
| 2 | 40.1868 | not given | not given | 5.8355 | 19.273486 |
| 3 | 54.8808 | 8.1 | 21.85 | 3.0198 | 34.367918 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -130.9715 | 1.3814 | 1.7424 / 49.4 | element 1, asphere |
| 2 | 20.3972 | 2.0093 | air | asphere |
| 3 | 22.0524 | 2.2604 | 1.7552 / 27.6 | element 2 |
| 4 | 397.2898 | 1.6325 | 1.80384 / 33.9 | element 3 |
| 5 | 11.6248 | 3.0139 | 1.48749 / 70.2 | element 4 |
| 6 | -24.3855 | 2.2604 | air |  |
| 7 | 121.4281 | 2.6372 | 1.5186 / 70.1 | element 5 |
| 8 | -11.2719 | 1.507 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -40.2721 | 2.7628 | 1.7424 / 49.4 | element 6, asphere |
| 11 | -31.8522 | 5.6511 | air |  |
| 12 | -9.0519 | 1.507 | 1.62041 / 60.3 | element 7 |
| 13 | -44.1496 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -99 | 5.381E-05 | -8.323E-07 | -5.029E-09 | 1.014E-10 |
| 2 | 6.91 | 1.272E-04 | -3.605E-07 | -1.576E-08 | 5.002E-11 |
| 10 | -4.119 | 4.964E-05 | 5.815E-07 | -3.636E-09 | 9.267E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.3815 | mm | 0.114 | printed | lens table of Embodiment 18 in text.md |
| f_2 | focal length | position 2 | 40.1868 | mm | 0.161 | printed | lens table of Embodiment 18 in text.md |
| f_3 | focal length | position 3 | 54.8808 | mm | 0.22 | printed | lens table of Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
