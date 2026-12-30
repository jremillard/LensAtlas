# Endoscope objective with zoom, 7 elements, 1.35 to 2.04 mm, f/6.4 to 11.7

- lens: US6252723B1/embodiment-11
- source: US6252723B1
- example: Embodiment 11, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.35 to 2.04
- f_number: 6.4 to 11.7
- half_field_deg: 65 to 28.3
- wavelength_um: 0.5876
- reading: AI

## Description

A front lens by Olympus for an endoscope that zooms and focuses on near tissue at the same time. 7
elements, all surfaces spherical. The plates are laser and color filters and the cover glass of the
sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | object distance | F-number | half field (deg) | d11 | d13 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 1.35 | 12 | 6.4 | 65 | 0.2 | 1.59 | 0.022 |
| 2 | 2.04 | 2.1 | 11.7 | 28.3 | 1.54 | 0.25 | 0.0195 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.88300 / 40.78 | element 1 |
| 2 | 0.7564 | 0.5 | air |  |
| 3 | infinity | 0.4 | 1.52287 / 59.89 | filter or cover plate |
| 4 | infinity | 0.03 | air |  |
| 5 | infinity | 0.62 | 1.51400 / 75.00 | filter or cover plate |
| 6 | infinity | 0.05 | air |  |
| 7 | 16.9172 | 0.6 | 1.51633 / 64.14 | element 2 |
| 8 | -1.5139 | 0.05 | air |  |
| 9 | 5.5489 | 0.5 | 1.51633 / 64.14 | element 3 |
| 10 | -2.7205 | 0.05 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -6.239 | 0.25 | 1.88300 / 40.76 | element 4 |
| 13 | 2.6147 | d13 | air |  |
| 14 | 6.1306 | 1.1 | 1.72916 / 54.68 | element 5 |
| 15 | -1.5473 | 0.25 | 1.84666 / 23.78 | element 6 |
| 16 | -3.6654 | 0.05 | air |  |
| 17 | 6.0286 | 0.6288 | 1.51633 / 64.14 | element 7 |
| 18 | infinity | 2.9631 | air |  |
| 19 | infinity | 1.5 | 1.51633 / 64.14 | filter or cover plate |
| 20 | infinity | 1 | 1.51633 / 64.14 | filter or cover plate |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.35 | mm | 0.0095 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 2.04 | mm | 0.0143 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 0.5000 for the space behind surface 10. It is 0.0500, as in the other
  embodiments: with it both focal lengths agree with the printed ones and the image lies on the
  sensor.
- The sensor lies on the last surface. The calculated image is 0.022 and 0.019 mm behind it at the
  two positions. The patent gives an image height of 1.21 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
