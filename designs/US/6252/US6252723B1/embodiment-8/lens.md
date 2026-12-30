# Endoscope objective with zoom, 5 elements, 1.83 to 2.13 mm, f/8.9 to 12.3

- lens: US6252723B1/embodiment-8
- source: US6252723B1
- example: Embodiment 8, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.83 to 2.13
- f_number: 8.9 to 12.3
- half_field_deg: 65.5 to 37.65
- wavelength_um: 0.5876
- reading: AI

## Description

A front lens by Olympus for an endoscope that zooms and focuses on near tissue at the same time. 5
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

| position | focal length | object distance | F-number | half field (deg) | d9 | d12 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 1.83 | 14.4 | 8.9 | 65.5 | 0.2 | 2.2 | 0.083 |
| 2 | 2.13 | 2 | 12.3 | 37.65 | 2.09 | 0.31 | 0.1605 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.38 | 1.88300 / 40.78 | element 1 |
| 2 | 1.06 | 0.72 | air |  |
| 3 | infinity | 0.4 | 1.52287 / 59.89 | filter or cover plate |
| 4 | infinity | 0.03 | air |  |
| 5 | infinity | 0.62 | 1.51400 / 75.00 | filter or cover plate |
| 6 | infinity | 0.05 | air |  |
| 7 | 3.186 | 1.51 | 1.72916 / 54.68 | element 2 |
| 8 | -2.366 | 0.05 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | infinity | 0.28 | 1.59551 / 39.24 | element 3 |
| 11 | 2.92 | 0.18 | air |  |
| 12 | infinity | d12 | air |  |
| 13 | infinity | -0.08 | air |  |
| 14 | 4.296 | 1.8 | 1.72916 / 54.68 | element 4 |
| 15 | -2.035 | 0.32 | 1.84666 / 23.78 | element 5 |
| 16 | -5.875 | 2.09 | air |  |
| 17 | infinity | 1.2 | 1.51633 / 64.14 | filter or cover plate |
| 18 | infinity | 0.01 | 1.56384 / 60.67 | filter or cover plate |
| 19 | infinity | 1.2 | 1.53172 / 48.84 | filter or cover plate |
| 20 | infinity | 0.03 | 1.56384 / 60.67 | filter or cover plate |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.83 | mm | 0.0128 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 2.13 | mm | 0.0149 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The sensor lies on the last surface. The calculated image is 0.083 and 0.160 mm behind it at the
  two positions. The patent gives an image height of 1.61 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
