# Zoom lens, 10 elements, 5.98 to 28.11 mm, f/2.77 to 5.33

- lens: US7777967B2/embodiment-2
- source: US7777967B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.98 to 28.11
- f_number: 2.77 to 5.33
- half_field_deg: 39.05 to 9.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera device and personal digital
assistant". It has 10 elements and 6 aspheric surfaces. The focal length is 5.98 to 28.11 mm at
f/2.77 to 5.33, with a half field of 39.05 to 9.31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d16 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.98 | 2.77 | 39.05 | 33.68 | 2 | 5.39 | 3.5 | 1.199072 |
| 2 | 13.03 | not given | not given | 10.02 | 3.26 | 3.38 | 11.5 | 1.319294 |
| 3 | 28.11 | 5.33 | 9.31 | 2 | 7.55 | 18.62 | 12.92 | 1.101535 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.295 | 0.8 | 1.835 / 42.98 | element 1 |
| 2 | 13.278 | 4.65 | air | asphere |
| 3 | -101.975 | 1.76 | 1.62041 / 60.34 | element 2 |
| 4 | 11.365 | 1.92 | air | asphere |
| 5 | 15.664 | 2.28 | 1.84666 / 23.78 | element 3 |
| 6 | 26.96 | d6 | air |  |
| 7 | 8.631 | 1.25 | 1.62004 / 36.3 | element 4, asphere |
| 8 | 6.844 | 2.23 | 1.48749 / 70.44 | element 5 |
| 9 | 13.778 | 2.79 | air |  |
| 10 | 11.679 | 2.21 | 1.62041 / 60.34 | element 6, asphere |
| 11 | -68.086 | d11 | air |  |
| 12 | infinity | 1.2 | air | stop |
| 13 | 54.706 | 0.8 | 1.835 / 42.98 | element 7, asphere |
| 14 | 7.217 | 2.9 | 1.60311 / 60.69 | element 8 |
| 15 | -4.994 | 0.8 | 1.62004 / 36.3 | element 9 |
| 16 | 32.43 | d16 | air |  |
| 17 | -46.368 | 1.72 | 1.84666 / 23.78 | element 10, asphere |
| 18 | -17.828 | d18 | air |  |
| 19 | infinity | 0.93 | 1.54892 / 69.31 |  |
| 20 | infinity | 0.8 | air |  |
| 21 | infinity | 0.5 | 1.5 / 64 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.05096E-04 | -8.55125E-08 | -4.29449E-09 | 3.5115E-11 | -1.28629E-13 |
| 4 | 0 | 1.58008E-04 | -4.30492E-07 | 1.33889E-08 | -1.91542E-10 | 0 |
| 7 | 0 | -2.10795E-05 | -4.22243E-07 | 8.2129E-10 | -7.39595E-11 | 0 |
| 10 | 0 | -1.23362E-04 | -1.2939E-06 | -2.37575E-09 | -4.44832E-10 | 0 |
| 13 | 0 | -1.58521E-04 | -1.15517E-06 | 1.35463E-07 | -4.96443E-09 | 0 |
| 17 | 0 | -1.72387E-05 | 4.01376E-07 | -1.52468E-08 | 2.23354E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.98 | mm | 0.0239 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 13.03 | mm | 0.0521 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 28.11 | mm | 0.112 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** `f_2` is printed as 13.03 and calculates to 12.94, 0.7 % less. The two other
  positions agree within 0.1 %. With 3.78 in place of 3.38 for the space d16 it agrees too, so that
  space is probably a misprint. The printed numbers are kept.
