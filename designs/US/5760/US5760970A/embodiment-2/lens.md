# Zoom lens, 6 elements, 39.13 to 126.1 mm, f/4.8

- lens: US5760970A/embodiment-2
- source: US5760970A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.13 to 126.1
- f_number: 4.8
- half_field_deg: 28.3 to 9.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens of high magnification". It has 6
elements and 4 aspheric surfaces. The focal length is 39.13 to 126.1 mm at f/4.8, with a half field
of 28.3 to 9.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 39.13 | 4.8 | 28.3 | 3.401 | 16.849 | 8.494327 |
| 2 | 68 | not given | 17.9 | 11.758 | 8.3 | 33.519505 |
| 3 | 126.1 | not given | 9.8 | 19.1 | 2.369 | 81.947231 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.477 | 4.791 | 1.84666 / 23.83 | element 1 |
| 2 | 16.816 | 0.1 | air |  |
| 3 | 11.778 | 2.798 | 1.51742 / 52.15 | element 2, asphere |
| 4 | 19.072 | d4 | air |  |
| 5 | infinity | 1.651 | air | stop |
| 6 | -10.603 | 2.918 | 1.834 / 37.34 | element 3 |
| 7 | -18.567 | 0.1 | air | asphere |
| 8 | 37.709 | 3.219 | 1.48749 / 70.44 | element 4 |
| 9 | -11.305 | d9 | air | asphere |
| 10 | -24.515 | 3.563 | 1.68893 / 31.16 | element 5 |
| 11 | -17.381 | 0.8 | air | asphere |
| 12 | -14.662 | 1.6 | 1.62041 / 60.34 | element 6 |
| 13 | 167.789 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.18721 | -2.67508E-06 | -6.50922E-08 | 1.00554E-09 | -8.99805E-12 |
| 7 | -1.56799 | 3.88112E-06 | 1.93598E-06 | -8.97733E-08 | 1.97324E-09 |
| 9 | -0.21662 | 4.48209E-05 | -1.50008E-06 | 8.36167E-08 | -1.75611E-09 |
| 11 | -0.47082 | -4.74154E-05 | 9.81856E-08 | -1.02926E-09 | 2.68839E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.13 | mm | 0.157 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.5 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.52 | mm | 0.134 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 126.1 | mm | 0.504 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 81.95 | mm | 0.328 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
