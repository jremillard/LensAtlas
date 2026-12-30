# Zoom lens, 16 elements, 10.3 to 58.2 mm, f/1.65 to 2.52

- lens: US4824226A/embodiment-8
- source: US4824226A
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 58.2
- f_number: 1.65 to 2.52
- half_field_deg: 21.945 to 4.075
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system for video
camera". It has 16 elements with spherical surfaces only. The focal length is 10.3 to 58.2 mm at
f/1.65 to 2.52, with a half field of 21.945 to 4.075 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 1.65 | 21.945 | 1 | 20.064 | 5.203 | 11.77441 |
| 2 | 24 | not given | not given | 12.804 | 7.229 | 6.234 | 11.77392 |
| 3 | 58.2 | 2.52 | 4.075 | 20.167 | 4.6 | 1.5 | 11.77526 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.20366 | 1.3 | 1.80518 / 25.43 | element 1 |
| 2 | 34.69813 | 4.8 | 1.5168 / 59.48 | element 2 |
| 3 | -69.93388 | 0.1 | air |  |
| 4 | 26.52133 | 3 | 1.713 / 53.93 | element 3 |
| 5 | 96.1949 | d5 | air |  |
| 6 | 202.84511 | 0.9 | 1.7725 / 49.77 | element 4 |
| 7 | 12.78211 | 2.6 | air |  |
| 8 | -15.66182 | 0.8 | 1.713 / 53.93 | element 5 |
| 9 | 14.53013 | 2.8 | 1.80518 / 25.43 | element 6 |
| 10 | -63.86742 | d10 | air |  |
| 11 | -24.06913 | 0.9 | 1.80518 / 40.97 | element 7 |
| 12 | -566.25558 | d12 | air |  |
| 13 | 377.60215 | 3 | 1.67 / 57.07 | element 8 |
| 14 | -25.74103 | 0.1 | air |  |
| 15 | 39.8031 | 3 | 1.691 / 54.75 | element 9 |
| 16 | -87.87264 | 0.2 | air |  |
| 17 | infinity | 5 | 1.5168 / 64.12 | element 10 |
| 18 | infinity | 1.5 | air |  |
| 19 | infinity | 2.5 | air | stop |
| 20 | 27.75761 | 2.8 | 1.713 / 53.93 | element 11 |
| 21 | 69.57175 | 2.1 | air |  |
| 22 | -22.49059 | 0.8 | 1.80518 / 25.43 | element 12 |
| 23 | -275.59825 | 7.7 | air |  |
| 24 | 259.9712 | 3 | 1.713 / 53.93 | element 13 |
| 25 | -27.86643 | 0.29 | air |  |
| 26 | 28.93603 | 0.95 | 1.80518 / 25.43 | element 14 |
| 27 | 13.76125 | 3.19 | air |  |
| 28 | 18.41933 | 3.3 | 1.72 / 50.31 | element 15 |
| 29 | -137.38927 | 4 | air |  |
| 30 | infinity | 5.5 | 1.5168 / 64.12 | element 16 |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.0412 | printed | Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 58.2 | mm | 0.233 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 3 is printed as -9.93388, which cannot be: a digit is lost. With -69.93388
  all three focal lengths, the total length of 104.169 and a constant image distance follow, and the
  first group has the focal length 38.168 of Embodiments 1 to 4.
- The table was read by an AI from the text of the patent and traced before it was taken.
