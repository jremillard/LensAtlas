# Zoom lens, 16 elements, 70 to 243 mm, f/3.53 to 4.62

- lens: US5731897A/embodiment-1
- source: US5731897A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 70 to 243
- f_number: 3.53 to 4.62
- half_field_deg: 17.8 to 4.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with an image stabilizing function". It
has 16 elements with spherical surfaces only. The focal length is 70 to 243 mm at f/3.53 to 4.62,
with a half field of 17.8 to 4.97 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 70 | 3.53 | 17.8 | 1.27175 | 28.92918 | 3.20306 | 38.381884 |
| 2 | 243 | 4.62 | 4.97 | 49.96125 | 0.79038 | 6.99716 | 62.727169 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 183.627 | 1.7 | 1.749501 / 35.19 | element 1 |
| 2 | 69.3402 | 8.5 | 1.48749 / 70.24 | element 2 |
| 3 | -613.5196 | 0.2 | air |  |
| 4 | 84.413 | 8 | 1.48749 / 70.24 | element 3 |
| 5 | -360.3271 | d5 | air |  |
| 6 | -236.6212 | 2.3 | 1.69895 / 30.04 | element 4 |
| 7 | -91.7589 | 0.9 | 1.796681 / 45.37 | element 5 |
| 8 | 45.4981 | 5.7 | air |  |
| 9 | -35.4354 | 0.9 | 1.58913 / 61.09 | element 6 |
| 10 | 69.9837 | 4 | 1.90837 / 23.2 | element 7 |
| 11 | -259.3143 | d11 | air |  |
| 12 | 188.532 | 3.8 | 1.531721 / 48.97 | element 8 |
| 13 | -97.052 | 0.2 | air |  |
| 14 | 85.959 | 6.8 | 1.4645 / 65.77 | element 9 |
| 15 | -46.9977 | 1.5 | 1.79504 / 28.56 | element 10 |
| 16 | -165.4817 | d16 | air |  |
| 17 | 63.828 | 6.5 | 1.620409 / 60.14 | element 11 |
| 18 | -58.017 | 1 | 1.69911 / 27.83 | element 12 |
| 19 | -157.4591 | 3.9 | air |  |
| 20 | -258.2621 | 3.2 | 1.595071 / 35.51 | element 13 |
| 21 | -79.1374 | 1.4 | air |  |
| 22 | -75.941 | 1.6 | 1.772789 / 49.45 | element 14 |
| 23 | -268.2117 | 5 | air |  |
| 24 | infinity | 25 | air | stop |
| 25 | infinity | 20 | air |  |
| 26 | -23.1618 | 2.3 | 1.744 / 45 | element 15 |
| 27 | -33.7082 | 0.1 | air |  |
| 28 | 60.8316 | 2.8 | 1.648311 / 33.75 | element 16 |
| 29 | 94.4248 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70 | mm | 0.28 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 243 | mm | 0.972 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
