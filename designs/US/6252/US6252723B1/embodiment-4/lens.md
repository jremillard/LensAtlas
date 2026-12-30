# Endoscope objective with zoom, 11 elements, 1.87 to 2.46 mm, f/8.4 to 17.2

- lens: US6252723B1/embodiment-4
- source: US6252723B1
- example: Embodiment 4, in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.87 to 2.46
- f_number: 8.4 to 17.2
- half_field_deg: 57 to 6.05
- wavelength_um: 0.5876
- reading: AI

## Description

A front lens by Olympus for an endoscope that zooms and focuses on near tissue at the same time. 11
elements, all surfaces spherical. The plates are laser and color filters and the cover glass of the
sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | object distance | F-number | half field (deg) | d14 | d17 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1.87 | 14 | 8.4 | 57 | 0.3 | 3.08339 | -0.0818 |
| 2 | 2.46 | 2.4 | 17.2 | 6.05 | 3.08339 | 0.3 | -0.0321 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.88300 / 40.78 | element 1 |
| 2 | 0.8962 | 0.5558 | air |  |
| 3 | infinity | 0.62 | 1.51633 / 64.14 | filter or cover plate |
| 4 | infinity | 0.03 | air |  |
| 5 | infinity | 0.4 | 1.51633 / 64.14 | filter or cover plate |
| 6 | infinity | 0.05 | air |  |
| 7 | 1.748 | 0.6384 | 1.85026 / 32.29 | element 2 |
| 8 | 1.1023 | 1.3177 | 1.51633 / 64.14 | element 3 |
| 9 | -2.2516 | 0.05 | air |  |
| 10 | 5.0089 | 0.2999 | 1.81600 / 46.62 | element 4 |
| 11 | 1.7427 | 0.9 | 1.51633 / 64.14 | element 5 |
| 12 | -4.2864 | 0.05 | air |  |
| 13 | 6.178 | 0.5 | 1.51633 / 64.14 | element 6 |
| 14 | 20.6106 | d14 | air |  |
| 15 | infinity | 0.1 | air | stop |
| 16 | -4.7731 | 0.3 | 1.88300 / 40.76 | element 7 |
| 17 | 2.2863 | d17 | air |  |
| 18 | 8.4983 | 0.9 | 1.54072 / 47.23 | element 8 |
| 19 | -4.1683 | 0.05 | air |  |
| 20 | 5.0624 | 0.8 | 1.51633 / 64.14 | element 9 |
| 21 | 26.561 | 0.05 | air |  |
| 22 | 2.8523 | 1.7156 | 1.51633 / 64.14 | element 10 |
| 23 | -4.2658 | 0.458 | 1.84666 / 23.78 | element 11 |
| 24 | 3.6816 | 3.1035 | air |  |
| 25 | infinity | 2 | 1.51633 / 64.14 | filter or cover plate |
| 26 | infinity | 0.7 | 1.51633 / 64.14 | filter or cover plate |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.87 | mm | 0.0131 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 2.46 | mm | 0.0172 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1.94666 / 23.78 for element 9. It is 1.84666 / 23.78, the usual glass with this
  Abbe number (as in the other embodiments): with it both focal lengths agree with the printed ones
  and the image lies on the sensor.
- The sensor lies on the last surface. The calculated image is -0.082 and -0.032 mm behind it at the
  two positions. The patent gives an image height of 1.205 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
