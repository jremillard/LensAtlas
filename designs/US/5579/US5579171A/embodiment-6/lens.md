# Zoom lens, 15 elements, 36 to 131 mm

- lens: US5579171A/embodiment-6
- source: US5579171A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 131
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens equipped with the image stabilizing
function". It has 15 elements and one aspheric surface. The focal length is 36 to 131 mm. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d21 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | not given | not given | 2.6187 | 18.0101 | 12.0141 | 38.79428 |
| 2 | 131 | not given | not given | 28.8398 | 2.0865 | 8.3941 | 58.8282 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.5 | 1.5168 / 64.1 |  |
| 2 | infinity | 0.8 | air |  |
| 3 | 115.74 | 1.8 | 1.804581 / 25.5 | element 1 |
| 4 | 58.2897 | 9.3 | 1.518601 / 69.98 | element 2 |
| 5 | -162.344 | 0.1 | air |  |
| 6 | 37.7114 | 5.3 | 1.620409 / 60.14 | element 3 |
| 7 | 74.1044 | d7 | air |  |
| 8 | 71.9757 | 0.03 | 1.49712 / 56.34 | element 4, asphere |
| 9 | 71.9757 | 1.47 | 1.772789 / 49.45 | element 5 |
| 10 | 15.0513 | 5.8 | air |  |
| 11 | -25.8491 | 2.7 | 1.804581 / 25.5 | element 6 |
| 12 | -19.5436 | 1.2 | 1.748099 / 52.3 | element 7 |
| 13 | 70.403 | 0.5 | air |  |
| 14 | 38.5886 | 2.8 | 1.860741 / 23.01 | element 8 |
| 15 | 419.4661 | d15 | air |  |
| 16 | infinity | 1.3 | air | stop |
| 17 | 87.1471 | 2.9 | 1.5168 / 64.1 | element 9 |
| 18 | -61.073 | 0.1 | air |  |
| 19 | 27.3255 | 6.3 | 1.51835 / 60.23 | element 10 |
| 20 | -25.0149 | 1.5 | 1.80384 / 33.89 | element 11 |
| 21 | -1746.1922 | d21 | air |  |
| 22 | 35.4963 | 5.3 | 1.518601 / 69.98 | element 12 |
| 23 | -42.1821 | 1.9 | air |  |
| 24 | 252.1109 | 1.5 | 1.80384 / 33.89 | element 13 |
| 25 | 16.4778 | 7 | 1.61293 / 36.98 | element 14 |
| 26 | -57.6121 | 4 | air |  |
| 27 | -17.0684 | 1.5 | 1.772789 / 49.45 | element 15 |
| 28 | -36.4655 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -4.2831E-06 | -3.653E-08 | 1.6545E-10 | -4.7535E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.7946 | mm | 0.155 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 131 | mm | 0.524 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 58.8296 | mm | 0.235 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
