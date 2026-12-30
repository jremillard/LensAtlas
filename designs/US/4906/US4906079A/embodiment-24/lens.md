# Zoom lens, 8 elements, 9 to 50 mm, f/2

- lens: US4906079A/embodiment-24
- source: US4906079A
- example: Embodiment 24 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 50
- f_number: 2
- half_field_deg: 25 to 4.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 9 to 50 mm at f/2, with a half field of 25 to 4.8 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 2 | 25 | 0.2 | 0.8 | 45.163 | 11.99997 |
| 2 | 22 | 2 | not given | 25.88 | 11.899 | 8.384 | 12 |
| 3 | 50 | 2 | 4.8 | 41.094 | 2.139 | 2.93 | 11.99992 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.5344 | 1.9 | 1.78472 / 25.71 | element 1 |
| 2 | 32.3183 | 1.2 | air |  |
| 3 | 33.8648 | 11 | 1.6968 / 55.52 | element 2 |
| 4 | -1865.6796 | d4 | air |  |
| 5 | 130.1436 | 1.53 | 1.51633 / 64.15 | element 3 |
| 6 | 14.1888 | 6.12 | air |  |
| 7 | -21.8168 | 1.53 | 1.51633 / 64.15 | element 4 |
| 8 | 986.8691 | d8 | air |  |
| 9 | 79.8279 | 2.68 | 1.84666 / 23.88 | element 5 |
| 10 | 1469.7618 | d10 | air |  |
| 11 | infinity | 0.5344 | air | stop |
| 12 | 18.2634 | 4.853 | 1.834 / 37.16 | element 6 |
| 13 | -79.1152 | 4.0255 | air | asphere |
| 14 | -16.9639 | 1.5 | 1.76182 / 26.55 | element 7 |
| 15 | 12.1418 | 0.4003 | air |  |
| 16 | 13.8101 | 4.8887 | 1.6968 / 55.52 | element 8, asphere |
| 17 | -11.9902 | 1 | air |  |
| 18 | infinity | 5.3 | 1.51633 / 64.15 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -84.0968 | 1.5136E-05 | -3.8724E-09 | -3.7223E-09 |
| 16 | -0.6558 | -4.2179E-05 | -2.5964E-07 | 6.9289E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | Embodiment 24 in text.md |
| f_3 | focal length | position 3 | 50 | mm | 0.2 | printed | Embodiment 24 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading gives only a rounded range of focal lengths; the values without a printed counterpart
  are calculated from the table.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.016 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
