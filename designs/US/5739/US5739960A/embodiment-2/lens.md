# Zoom lens, embodiment 2

- lens: US5739960A/embodiment-2
- source: US5739960A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.9 to 14
- f_number: 2.8 to 2
- half_field_deg: 17.4 to 36.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens device with five lens units". It
has 14 elements and 2 aspheric surfaces. The focal length is 5.9 to 14 mm at f/2.8 to 2, with a half
field of 17.4 to 36.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d20 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14 | 2.8 | 17.4 | 0.8 | 4.74 | 1.42 | 4.72 | 2.13 |
| 2 | 9.54 | not given | not given | 6.54 | 2.44 | 3.64 | 2.5 | 2.13 |
| 3 | 5.9 | 2 | 36.8 | 18.17 | 0.54 | 5.47 | 0.68 | 2.13 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.492 | 0.8 | 1.7432 / 49.3 | element 1, asphere |
| 2 | 11.236 | 3.4 | air |  |
| 3 | 469.614 | 0.8 | 1.7432 / 49.3 | element 2 |
| 4 | 12.57 | 1.25 | air |  |
| 5 | 14.433 | 1.89 | 1.80518 / 25.4 | element 3 |
| 6 | 28.16 | d6 | air |  |
| 7 | 22.279 | 0.8 | 1.84666 / 23.8 | element 4 |
| 8 | 10.752 | 1.9 | 1.7725 / 49.6 | element 5 |
| 9 | -35.126 | 0.1 | air |  |
| 10 | 11.879 | 1.2 | 1.7725 / 49.6 | element 6 |
| 11 | 37.124 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | -16.164 | 1.2 | 1.84666 / 23.8 | element 7 |
| 14 | -7.722 | 0.7 | 1.56757 / 58.4 | element 8 |
| 15 | 10.696 | d15 | air |  |
| 16 | -10.106 | 0.7 | 1.84666 / 25.8 | element 9 |
| 17 | 16.408 | 1.6 | 1.7725 / 49.6 | element 10 |
| 18 | -17.585 | 0.1 | air |  |
| 19 | 30.283 | 1.8 | 1.7432 / 49.3 | element 11 |
| 20 | -13.325 | d20 | air | asphere |
| 21 | -24.418 | 0.8 | 1.80518 / 25.4 | element 12 |
| 22 | -52.777 | 1.4 | air |  |
| 23 | -9.666 | 1.5 | 1.6968 / 55.5 | element 13 |
| 24 | -8.474 | 0.1 | air |  |
| 25 | 11.918 | 2.2 | 1.6968 / 55.5 | element 14 |
| 26 | 40.575 | 2.2 | air |  |
| 27 | infinity | 5 | 1.51633 / 64.2 | glass block |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.8344E-05 | 1.99462E-08 | 9.0222E-10 |
| 20 | 0 | 1.94349E-04 | 3.07401E-06 | -2.67122E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 2.13 | mm | 0.084 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 9.54 | mm | 0.0382 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 2.13 | mm | 0.05724 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 5.9 | mm | 0.0236 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 2.13 | mm | 0.0354 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the back focus 9.33 from the surface in front of the glass block. The value here
  is what is left behind the block.
- The patent also prints a table with the shape of both aspheric surfaces. The terms of this table
  give it to the last digit.
- The table prints C = -3.07401e-6 for surface 20. The printed shape of the surface (and the sharp
  image) needs +3.07401e-6, so the plus sign is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
