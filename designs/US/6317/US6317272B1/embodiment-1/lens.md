# Zoom lens, 10 elements, 8.08 to 44.8 mm, f/2.88 to 3.12

- lens: US6317272B1/embodiment-1
- source: US6317272B1
- example: Embodiment 1, tables 1 and 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.08 to 44.8
- f_number: 2.88 to 3.12
- half_field_deg: 33.1 to 6.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 10 elements and 2
aspheric surfaces. The focal length is 8.08 to 44.8 mm at f/2.88 to 3.12, with a half field of 33.1
to 6.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.08 | 2.88 | 33.1 | 1.03 | 19.375 | 9.029 | 16.476 | -0.0002478117 |
| 2 | 20.2 | not given | not given | 11.699 | 8.707 | 5.297 | 20.208 | -0.0004723709 |
| 3 | 44.8 | 3.12 | 6.1 | 18.727 | 1.678 | 4.926 | 20.579 | -0.0003001645 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.0393 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 32.165 | 6.47 | 1.62041 / 60.3 | element 2 |
| 3 | -274.0495 | 0.13 | air |  |
| 4 | 27.9582 | 4.2 | 1.713 / 53.9 | element 3 |
| 5 | 93.879 | d5 | air |  |
| 6 | infinity | 1 | 1.883 / 40.8 | element 4 |
| 7 | 8.7967 | 3.633 | air |  |
| 8 | -22.0199 | 1.66 | 1.48749 / 70.4 | element 5 |
| 9 | 10.589 | 2.93 | 1.84666 / 23.8 | element 6 |
| 10 | 36.9291 | d10 | air |  |
| 11 | infinity | 1.125 | air | stop |
| 12 | 16.5772 | 1.95 | 1.5176 / 63.5 | element 7, asphere |
| 13 | infinity | d13 | air |  |
| 14 | 12.1536 | 1.8 | 1.84666 / 23.8 | element 8 |
| 15 | 7.041 | 3.5 | 1.48749 / 70.4 | element 9 |
| 16 | -24.6606 | 1.087 | air |  |
| 17 | -7.0389 | 1.85 | 1.5176 / 63.5 | element 10 |
| 18 | -6.7477 | d18 | air | asphere |
| 19 | infinity | 1.2 | 1.5168 / 64.2 | cover glass |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.2257538234 | -3.154268352E-05 | -6.214297832E-07 | 3.820617076E-08 | -1.057579273E-09 |
| 18 | -0.2942010207 | 4.98474171E-05 | -1.395366239E-06 | 1.254094025E-08 | -9.724176338E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.08 | mm | 0.0323 | printed | Embodiment 1, tables 1 and 2, in text.md |
| f_2 | focal length | position 2 | 20.2 | mm | 0.0808 | printed | Embodiment 1, tables 1 and 2, in text.md |
| f_3 | focal length | position 3 | 44.8 | mm | 0.179 | printed | Embodiment 1, tables 1 and 2, in text.md |
| total | distance from surface 1 to the paraxial image | position 1 | 80 | mm | 0.06 | printed | text below the table, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the aspheric terms calls them A_2 to A_5. The formula in the text shows that they
  belong to the powers 4, 6, 8 and 10.
- The table was read by an AI from the text of the patent and traced before it was taken.
