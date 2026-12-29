# Camera lens, 22 elements, 29 to 294 mm, f/3.59 to 5.9

- lens: US5956184A/embodiment-6
- source: US5956184A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 22
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 29 to 294
- f_number: 3.59 to 5.9
- half_field_deg: 38.07 to 4.09
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens system having high zoom ratio". It has
22 elements and one aspheric surface. The focal length is 29 to 294 mm at f/3.59 to 5.9, with a half
field of 38.07 to 4.09 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d23 | d31 | d37 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.59 | 38.07 | 0.82109 | 30.8531 | 8.57436 | 16.25105 | 2.98313 | 46.366605 |
| 2 | 50 | not given | not given | 19.75324 | 16.96953 | 11.09865 | 11.20248 | 3.83166 | 68.236618 |
| 3 | 150 | not given | not given | 69.18893 | 1.5526 | 9.55104 | 10.39095 | 5.81904 | 107.015028 |
| 4 | 294 | 5.9 | 4.09 | 90.23184 | 1.04952 | 23.47615 | 1.34926 | 0.97352 | 137.786718 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.138 | 2.5 | 1.834 / 37.2 | element 1 |
| 2 | 79.2745 | 9.2 | 1.49782 / 82.52 | element 2 |
| 3 | 738.5144 | 0.15 | air |  |
| 4 | 87.4761 | 7.8 | 1.49782 / 82.52 | element 3 |
| 5 | 1222.3469 | d5 | air |  |
| 6 | 99.042 | 1.8 | 1.840421 / 43.35 | element 4, asphere |
| 7 | 22.2295 | 7.5 | air |  |
| 8 | -66.1104 | 1.5 | 1.840421 / 43.35 | element 5 |
| 9 | 44.8515 | 2.6157 | air |  |
| 10 | 40.7326 | 6 | 1.69911 / 27.83 | element 6 |
| 11 | -45.4841 | 2 | air |  |
| 12 | -24.0961 | 1.5 | 1.840421 / 43.35 | element 7 |
| 13 | 167.8363 | 3.5 | 1.71736 / 29.46 | element 8 |
| 14 | -49.3957 | d14 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 241.7696 | 4.5 | 1.48749 / 70.41 | element 9 |
| 17 | -46.132 | 0.15 | air |  |
| 18 | 36.2261 | 8.5 | 1.48749 / 70.41 | element 10 |
| 19 | -42.1086 | 1.7 | 1.834 / 37.2 | element 11 |
| 20 | -1528.2908 | d20 | air |  |
| 21 | -100.7868 | 5 | 1.648311 / 33.75 | element 12 |
| 22 | -31.1787 | 1.6 | 1.603001 / 65.42 | element 13 |
| 23 | 132.2303 | d23 | air |  |
| 24 | 625.5176 | 1.8 | 1.834 / 37.2 | element 14 |
| 25 | 44.5885 | 8 | 1.518601 / 69.98 | element 15 |
| 26 | -48.5517 | 0.1 | air |  |
| 27 | 51.2229 | 6.8 | 1.603001 / 65.42 | element 16 |
| 28 | -85.4353 | 0.1 | air |  |
| 29 | 73.4277 | 6 | 1.48749 / 70.41 | element 17 |
| 30 | -61.6908 | 2 | 1.834 / 37.2 | element 18 |
| 31 | -539.8333 | d31 | air |  |
| 32 | -740.0834 | 5.5 | 1.625882 / 35.7 | element 19 |
| 33 | -33.3134 | 1.7 | 1.796681 / 45.37 | element 20 |
| 34 | 65.6734 | 6 | air |  |
| 35 | -39.5936 | 1.7 | 1.79631 / 40.9 | element 21 |
| 36 | -57.2371 | 4 | 1.531721 / 48.97 | element 22 |
| 37 | -32.7622 | d37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | 3.1235 | -2.024E-07 | 2.3129E-06 | 1.5669E-07 | -1.6793E-09 | -1.6378E-10 | 3.5002E-12 | 2.6688E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 46.36667 | mm | 0.185 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 68.23671 | mm | 0.273 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 150 | mm | 0.6 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 107.01519 | mm | 0.428 | printed | lens table of Embodiment 6 in text.md |
| f_4 | focal length | position 4 | 294 | mm | 1.18 | printed | lens table of Embodiment 6 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 137.78702 | mm | 0.551 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
