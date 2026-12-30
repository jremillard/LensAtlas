# Zoom lens, 16 elements, 21.7 to 49.1 mm, f/4.6 to 5.8

- lens: US5416639A/embodiment-5
- source: US5416639A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 21.7 to 49.1
- f_number: 4.6 to 5.8
- half_field_deg: 44.85 to 23.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 16 elements and
2 aspheric surfaces. The focal length is 21.7 to 49.1 mm at f/4.6 to 5.8, with a half field of 44.85
to 23.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d17 | d23 | d29 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 21.7 | 4.6 | 44.85 | 24.295 | 1.7 | 9.348 | 0.88 | 38.17119 |
| 2 | 32.8 | not given | not given | 10.044 | 5.823 | 9.115 | 11.241 | 38.27995 |
| 3 | 49.1 | 5.8 | 23.75 | 1.553 | 12.218 | 2.87 | 19.58 | 38.55181 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 177.9797 | 1.1 | 1.83481 / 42.72 | element 1 |
| 2 | 26.4545 | 4.3702 | air | asphere |
| 3 | 137.3708 | 3.2516 | 1.84666 / 23.78 | element 2 |
| 4 | -216.0576 | 0.12 | air |  |
| 5 | -375.6913 | 1.1 | 1.6968 / 55.52 | element 3 |
| 6 | 20.8564 | 3.0928 | air | asphere |
| 7 | 32.7988 | 1.1 | 1.83481 / 42.72 | element 4 |
| 8 | 24.5952 | 0.15 | air |  |
| 9 | 25.0765 | 6.4614 | 1.64769 / 33.8 | element 5 |
| 10 | 4915.9863 | d10 | air |  |
| 11 | 68.2574 | 1.4583 | 1.804 / 46.57 | element 6 |
| 12 | 110.1335 | 0.12 | air |  |
| 13 | 62.8476 | 3.6724 | 1.84666 / 23.88 | element 7 |
| 14 | 23.5782 | 3.382 | 1.6968 / 56.49 | element 8 |
| 15 | 250.1688 | 0.1 | air |  |
| 16 | 24.6446 | 3.9206 | 1.617 / 62.79 | element 9 |
| 17 | -103.4564 | d17 | air |  |
| 18 | infinity | 1 | air | stop |
| 19 | -228.5059 | 1.6067 | 1.84666 / 23.88 | element 10 |
| 20 | -29.6935 | 1.3807 | 1.50378 / 66.81 | element 11 |
| 21 | -20.666 | 0.2447 | air |  |
| 22 | -18.859 | 1.1 | 1.7432 / 49.31 | element 12 |
| 23 | 26.0834 | d23 | air |  |
| 24 | -180.3876 | 3.1619 | 1.603 / 65.48 | element 13 |
| 25 | -23.5483 | 0.1 | air |  |
| 26 | 1970.0412 | 5.2686 | 1.497 / 81.61 | element 14 |
| 27 | -16.9041 | 0.167 | air |  |
| 28 | -16.837 | 1.1 | 1.834 / 37.16 | element 15 |
| 29 | -51.9298 | d29 | air |  |
| 30 | -92.3954 | 3.2285 | 1.617 / 62.79 | element 16 |
| 31 | -38.2959 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.751E-05 | -1.3193E-08 | 5.6055E-11 | -7.7772E-14 |
| 6 | 0 | 8.1144E-06 | -2.296E-10 | -1.2606E-10 | 9.1554E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.7 | mm | 0.0868 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 32.8 | mm | 0.131 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 49.1 | mm | 0.196 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the radius of surface 1 is 177.9797, the patent
  text has 107.9797. With this number the printed focal lengths follow within 0.13 %, and the
  magnifications of the second group (-0.5723, -1.1200) are met much better.
- Misprint corrected: the patent text has 2ω = 49.7 degrees for position 1. It is read as 89.7. The
  half field of 44.85 degrees gives an image height of 21.6 mm (focal length times tangent), as
  position 3 does.
- The table was read by an AI from the text of the patent and traced before it was taken.
