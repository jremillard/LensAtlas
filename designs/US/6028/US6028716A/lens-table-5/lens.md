# Zoom lens, 12 elements, 29.47 to 80.02 mm, f/3.8 to 8.79

- lens: US6028716A/lens-table-5
- source: US6028716A
- example: Lens table 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.47 to 80.02
- f_number: 3.8 to 8.79
- half_field_deg: 36.3 to 15.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements and 2 aspheric
surfaces. The focal length is 29.47 to 80.02 mm at f/3.8 to 8.79, with a half field of 36.3 to 15.15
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
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d22 |
|---|---|---|---|---|---|---|
| 1 | 29.47 | 3.8 | 36.3 | 12.01 | 8.72 | 6.106112 |
| 2 | 51.94 | not given | not given | 11 | 2.56 | 27.693919 |
| 3 | 80.02 | 8.79 | 15.15 | 0.8 | 2.48 | 41.789026 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.99 | 2.85 | 1.51633 / 64.2 | element 1 |
| 2 | -79.2 | 0.84 | air |  |
| 3 | -58.17 | 1.2 | 1.88299 / 40.8 | element 2 |
| 4 | 18.99 | 1.07 | air |  |
| 5 | 19.98 | 3.35 | 1.80518 / 25.4 | element 3 |
| 6 | 81.43 | d6 | air |  |
| 7 | 14.33 | 0.9 | 1.84665 / 23.8 | element 4 |
| 8 | 15.71 | 4.8 | 1.48749 / 70.2 | element 5 |
| 9 | -16.46 | 0.9 | 1.84665 / 23.8 | element 6 |
| 10 | -25.87 | 2.36 | air |  |
| 11 | infinity | 2.7 | air | stop |
| 12 | -26.7 | 2.42 | 1.80518 / 25.4 | element 7, asphere |
| 13 | 65.44 | 1 | air |  |
| 14 | -59.75 | 1 | 1.65159 / 58.5 | element 8 |
| 15 | 27.74 | 5.8 | 1.804 / 46.6 | element 9 |
| 16 | -14.65 | d16 | air | asphere |
| 17 | -25 | 2.49 | 1.84665 / 23.8 | element 10 |
| 18 | -17.35 | 0.4 | air |  |
| 19 | -23.62 | 1.3 | 1.69679 / 55.5 | element 11 |
| 20 | -62.18 | 4 | air |  |
| 21 | -16 | 1.99 | 1.77249 / 49.6 | element 12 |
| 22 | -170.6 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 12 | -1.6839 | -1.773E-04 | 2.03E-07 |
| 16 | -3.383 | -1.044E-04 | 1.158E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.47 | mm | 0.118 | printed | lens table of Lens table 5 in text.md |
| f_2 | focal length | position 2 | 51.94 | mm | 0.208 | printed | lens table of Lens table 5 in text.md |
| f_3 | focal length | position 3 | 80.02 | mm | 0.32 | printed | lens table of Lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
