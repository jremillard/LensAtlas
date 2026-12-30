# Zoom lens, 8 elements, 9.03 to 49.99 mm, f/2

- lens: US4906079A/embodiment-23
- source: US4906079A
- example: Embodiment 23 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.03 to 49.99
- f_number: 2
- half_field_deg: 25 to 4.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 3
aspheric surfaces. The focal length is 9.03 to 49.99 mm at f/2, with a half field of 25 to 4.8
degrees. The table gives 3 positions.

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
| 1 | 9.03 | 2 | 25 | 0.2 | 0.8 | 44.526 | 10.47463 |
| 2 | 22.041 | 2 | not given | 25.682 | 12.199 | 7.645 | 10.45538 |
| 3 | 49.99 | 2 | 4.8 | 40.757 | 0.8 | 3.969 | 10.41334 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.3751 | 1.9 | 1.80518 / 25.43 | element 1 |
| 2 | 32.061 | 1.3558 | air |  |
| 3 | 33.9112 | 10 | 1.6968 / 55.52 | element 2 |
| 4 | -1341.8259 | d4 | air |  |
| 5 | 238.1045 | 1.53 | 1.48749 / 70.2 | element 3 |
| 6 | 15.3165 | 6.12 | air |  |
| 7 | -33.9198 | 1.53 | 1.48749 / 70.2 | element 4 |
| 8 | 47.4871 | d8 | air |  |
| 9 | 57.8704 | 2.68 | 1.84666 / 23.88 | element 5 |
| 10 | 165.2504 | d10 | air |  |
| 11 | infinity | 0.5344 | air | stop |
| 12 | 15.5559 | 5.3688 | 1.713 / 53.84 | element 6, asphere |
| 13 | -59.5659 | 4.1627 | air | asphere |
| 14 | -14.6363 | 1.5 | 1.69895 / 30.12 | element 7 |
| 15 | 12.3428 | 0.3931 | air |  |
| 16 | 13.2176 | 5.0166 | 1.6968 / 55.52 | element 8 |
| 17 | -12.7471 | 1 | air | asphere |
| 18 | infinity | 5.3 | 1.51633 / 64.15 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0.0798 | -1.8381E-05 | -5.4335E-07 | 2.7831E-09 |
| 13 | 3.3655 | -7.74E-07 | -5.013E-07 | -6.9081E-10 |
| 17 | -1.4297 | 4.8521E-05 | -2.6079E-06 | 7.7605E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.03 | mm | 0.0361 | printed | Embodiment 23 in text.md |
| f_3 | focal length | position 3 | 49.99 | mm | 0.2 | printed | Embodiment 23 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading gives only a rounded range of focal lengths; the values without a printed counterpart
  are calculated from the table.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0081 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
