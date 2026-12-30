# Zoom lens, 12 elements, 6.36 to 60 mm, f/2.6 to 5.4

- lens: US7843647B2/table-1
- source: US7843647B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.36 to 60
- f_number: 2.6 to 5.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Imaging apparatus, imaging method and high zoom
ratio zoom lens system". It has 12 elements and one aspheric surface. The focal length is 6.36 to 60
mm at f/2.6 to 5.4. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d20 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.36 | 2.6 | not given | 1.58729 | 22.98517 | 9.89944 | 2.90783 | 1.024719 |
| 2 | 28 | not given | not given | 15.69746 | 7.63292 | 5.01384 | 18.06457 | 1.024638 |
| 3 | 60 | 5.4 | not given | 22.0633 | 2.74873 | 3.95498 | 26.11013 | 1.02453 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.9711 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 29.4301 | 3.3 | 1.696797 / 55.53 | element 2 |
| 3 | 5378.9855 | 0.1 | air |  |
| 4 | 33.8916 | 2.3 | 1.49782 / 82.56 | element 3 |
| 5 | 117.7111 | d5 | air |  |
| 6 | 411.5528 | 1 | 1.882997 / 40.76 | element 4 |
| 7 | 9.1748 | 2.8 | air |  |
| 8 | -14.4058 | 1 | 1.58913 / 61.14 | element 5 |
| 9 | 10.8161 | 2.3 | 1.808095 / 22.76 | element 6 |
| 10 | -352.1299 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 14.2018 | 2.3 | 1.563839 / 60.67 | element 7 |
| 13 | -19.3736 | 1.4 | air |  |
| 14 | -12.1858 | 1 | 1.84666 / 23.78 | element 8 |
| 15 | -32.4283 | d15 | air |  |
| 16 | 103.3476 | 2.2 | 1.80432 / 40.87 | element 9 |
| 17 | -16.9719 | 0.1 | air | asphere |
| 18 | 8.5267 | 3.6 | 1.49782 / 82.56 | element 10 |
| 19 | -17.5207 | 1.1 | 1.882997 / 40.76 | element 11 |
| 20 | 9.6921 | d20 | air |  |
| 21 | 14.2621 | 1.9 | 1.531717 / 48.84 | element 12 |
| 22 | 75.3615 | 5 | air |  |
| 23 | infinity | 1.6 | 1.54437 / 70.51 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 |
|---|---|---|---|
| 17 | -1.129 | -1.7708E-07 | 1.5146E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.36 | mm | 0.0254 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.02477 | mm | 0.006 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.02477 | mm | 0.014 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.02477 | mm | 0.03 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
