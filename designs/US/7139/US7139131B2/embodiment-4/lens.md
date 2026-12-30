# Zoom lens, 14 elements, 7.4 to 49.93 mm, f/2.45 to 3.6

- lens: US7139131B2/embodiment-4
- source: US7139131B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.4 to 49.93
- f_number: 2.45 to 3.6
- half_field_deg: 37.1 to 6.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the same". It has 14 elements and 3 aspheric surfaces. The focal length is 7.4 to 49.93 mm at
f/2.45 to 3.6, with a half field of 37.1 to 6.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 7.4 | 2.45 | 37.1 | 1.5 | 21.74 | 3.68 | 7.869423 |
| 2 | 24.23 | not given | not given | 22.11 | 7.07 | 18.43 | 8.017 |
| 3 | 49.93 | 3.6 | 6.4 | 33.24 | 2.62 | 27.59 | 5.863777 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.953 | 1.8 | 2.0033 / 28.3 | element 1 |
| 2 | 38.458 | 5.4 | 1.696797 / 55.5 | element 2 |
| 3 | 240.106 | 0.2 | air |  |
| 4 | 42.228 | 4 | 1.603112 / 60.6 | element 3 |
| 5 | 213.904 | d5 | air |  |
| 6 | 65.018 | 1.1 | 1.772499 / 49.6 | element 4 |
| 7 | 9.57 | 4.51 | air |  |
| 8 | -92.182 | 0.9 | 1.712995 / 53.9 | element 5 |
| 9 | 20.596 | 1.41 | air |  |
| 10 | 34.712 | 3.3 | 1.84666 / 23.9 | element 6, asphere |
| 11 | -24.754 | 0.42 | air | asphere |
| 12 | -16.223 | 0.8 | 1.882997 / 40.8 | element 7 |
| 13 | -52.307 | d13 | air |  |
| 14 | infinity | 0.8 | air | stop |
| 15 | 10.752 | 4 | 1.7433 / 49.3 | element 8, asphere |
| 16 | -1517.334 | 4 | 1.647689 / 33.8 | element 9 |
| 17 | 9.583 | 1.43 | air |  |
| 18 | 67.785 | 0.8 | 1.60342 / 38 | element 10 |
| 19 | 10.688 | 4.6 | 1.496999 / 81.5 | element 11 |
| 20 | -26.644 | 2 | air |  |
| 21 | 18.138 | 3 | 1.43387 / 95.1 | element 12 |
| 22 | -148.961 | d22 | air |  |
| 23 | 23.486 | 2.8 | 1.772499 / 49.6 | element 13 |
| 24 | -61.733 | 0.9 | 1.84666 / 23.9 | element 14 |
| 25 | 160.586 | 2 | air |  |
| 26 | infinity | 2.4 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -5.22197 | 6.2067E-05 | -2.94467E-07 | -2.08546E-09 | -1.581298E-10 |
| 11 | 1.69413 | -5.28431E-06 | -2.59025E-07 | -1.09156E-08 | -2.01132E-12 |
| 15 | -0.458147 | -1.97178E-05 | 3.87206E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.4 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 24.23 | mm | 0.0969 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 49.93 | mm | 0.2 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Corrected misprint:** the aspheric term A10 of surface 10 is -1.581298E-10, not 1.581298E-10;
  the sign is wrong in the patent. Traced with TrueRay, the light spots from the middle to the edge
  of the field are now at position 1 0.74, 2.8, 3.1, 11; at position 2 0.81; at position 3 2.3, 2.6,
  2.9, 4.7 micrometers (rms radius); with the printed value they are 0.74, 7.3, 53, 446; 0.77; 4.6,
  6, 7.2, 9.6. No other single wrong digit, sign or power of ten in the table does as well, and the
  printed focal lengths don't depend on this value.
