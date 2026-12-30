# Endoscope objective with zoom, 6 elements, 1.14 to 1.53 mm, f/7.3 to 12

- lens: US6252723B1/embodiment-10
- source: US6252723B1
- example: Embodiment 10, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.14 to 1.53
- f_number: 7.3 to 12
- half_field_deg: 66.45 to 32.65
- wavelength_um: 0.5876
- reading: AI

## Description

A front lens by Olympus for an endoscope that zooms and focuses on near tissue at the same time. 6
elements, all surfaces spherical. The plates are laser and color filters and the cover glass of the
sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | object distance | F-number | half field (deg) | d9 | d11 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1.14 | 12 | 7.3 | 66.45 | 0.15 | 1.32311 | 0.0596 |
| 2 | 1.53 | 2.2 | 12 | 32.65 | 1.32311 | 0.15 | 0.0947 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.26 | 1.88300 / 40.78 | element 1 |
| 2 | 0.7216 | 0.4587 | air |  |
| 3 | infinity | 0.4 | 1.52287 / 59.89 | filter or cover plate |
| 4 | infinity | 0.03 | air |  |
| 5 | infinity | 0.62 | 1.51400 / 75.00 | filter or cover plate |
| 6 | infinity | 0.04 | air |  |
| 7 | 3.6037 | 0.6175 | 1.88300 / 40.76 | element 2 |
| 8 | -1.8142 | 0.05 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -8.7484 | 0.2 | 1.90135 / 3.1 | element 3 |
| 11 | 2.585 | d11 | air |  |
| 12 | infinity | 0 | air |  |
| 13 | 3.6204 | 0.6208 | 1.88300 / 40.76 | element 4 |
| 14 | -3.7375 | 0.05 | air |  |
| 15 | 4.4029 | 0.8061 | 1.51633 / 64.14 | element 5 |
| 16 | -1.6972 | 0.2 | 1.84666 / 23.78 | element 6 |
| 17 | 39.0105 | 1.2038 | air |  |
| 18 | infinity | 1.1 | 1.51633 / 64.14 | filter or cover plate |
| 19 | infinity | 0.8 | 1.51633 / 64.14 | filter or cover plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.14 | mm | 0.008 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 1.53 | mm | 0.0107 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints "0.7.216" for the radius of surface 2. It is 0.7216: with it both focal lengths
  agree with the printed ones.
- The sensor lies on the last surface. The calculated image is 0.060 and 0.095 mm behind it at the
  two positions. The patent gives an image height of 1.05 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
