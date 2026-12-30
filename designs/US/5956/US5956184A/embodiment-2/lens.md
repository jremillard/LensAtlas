# Zoom lens, 20 elements, 29 to 294 mm, f/3.63 to 5.77

- lens: US5956184A/embodiment-2
- source: US5956184A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 29 to 294
- f_number: 3.63 to 5.77
- half_field_deg: 38 to 4.12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system having high zoom ratio". It has
20 elements and 1 aspheric surface. The focal length is 29 to 294 mm at f/3.63 to 5.77, with a half
field of 38 to 4.12 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d23 | d36 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.63 | 38 | 0.76465 | 32.30941 | 9.97212 | 17.82244 | 50.49823 |
| 2 | 50 | not given | not given | 19.63255 | 18.92869 | 11.34392 | 13.70705 | 75.19054 |
| 3 | 150 | not given | not given | 67.95868 | 7.68513 | 20.61456 | 5.05152 | 116.48131 |
| 4 | 294 | 5.77 | 4.12 | 93.09529 | 1.15708 | 24.60172 | 3.19284 | 122.31625 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.4066 | 2 | 1.834 / 37.2 | element 1 |
| 2 | 77.5451 | 9 | 1.49782 / 82.52 | element 2 |
| 3 | 854.3724 | 0.1 | air |  |
| 4 | 89.068 | 7.5 | 1.49782 / 82.52 | element 3 |
| 5 | 1038.6458 | d5 | air |  |
| 6 | 66.7926 | 1.7 | 1.772789 / 49.45 | element 4, asphere |
| 7 | 19.3055 | 8.5 | air |  |
| 8 | -41.6467 | 1.5 | 1.772789 / 49.45 | element 5 |
| 9 | 53.4618 | 3.6482 | air |  |
| 10 | 45.149 | 6.5 | 1.69911 / 27.83 | element 6 |
| 11 | -32.322 | 1.2 | air |  |
| 12 | -24.991 | 1.4 | 1.840421 / 43.35 | element 7 |
| 13 | -90.6965 | d13 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | 65.1652 | 5.5 | 1.5168 / 64.1 | element 8 |
| 16 | -50.0773 | 0.1 | air |  |
| 17 | 58.2695 | 6 | 1.48749 / 70.41 | element 9 |
| 18 | -46.0907 | 1.7 | 1.834 / 37.2 | element 10 |
| 19 | 3645.4902 | d19 | air |  |
| 20 | -63.5089 | 3 | 1.648311 / 33.75 | element 11 |
| 21 | -36.5188 | 0.8 | air |  |
| 22 | -30.6473 | 1.6 | 1.603001 / 65.42 | element 12 |
| 23 | -255.2228 | d23 | air |  |
| 24 | -104.9337 | 1.8 | 1.834 / 37.2 | element 13 |
| 25 | 74.2827 | 7 | 1.48749 / 70.41 | element 14 |
| 26 | -34.4285 | 0.1 | air |  |
| 27 | 36.2477 | 8.5 | 1.651599 / 58.5 | element 15 |
| 28 | -79.3479 | 0.1 | air |  |
| 29 | 94.9143 | 7 | 1.48749 / 70.41 | element 16 |
| 30 | -39.0224 | 2 | 1.834 / 37.2 | element 17 |
| 31 | 296.9761 | 2 | air |  |
| 32 | -122.9844 | 1.7 | 1.840421 / 43.35 | element 18 |
| 33 | 23.3521 | 9 | 1.648311 / 33.75 | element 19 |
| 34 | -90.9369 | 2.5 | air |  |
| 35 | -36.5081 | 2.5 | 1.796681 / 45.37 | element 20 |
| 36 | -49.2418 | d36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | 2.1155 | 1.1275E-06 | 1.0944E-06 | 1.4691E-07 | -6.298E-10 | -1.3207E-10 | -7.2066E-12 | 4.7008E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 50.49823 | mm | 0.174 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 75.19054 | mm | 0.3 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 150 | mm | 0.6 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 116.48131 | mm | 0.9 | printed | Embodiment 2 in text.md |
| f_4 | focal length | position 4 | 294 | mm | 1.18 | printed | Embodiment 2 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 122.31625 | mm | 1.764 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints F-number and field for the two ends only.
- The text prints the first thickness as 210000. It is read as 2.0000: the focal lengths then follow
  to five digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
