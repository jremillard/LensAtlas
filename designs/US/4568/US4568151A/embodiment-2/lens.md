# Camera lens, 5 elements, 10 mm, f/2.8

- lens: US4568151A/embodiment-2
- source: US4568151A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.8
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 5
elements with spherical surfaces only. The focal length is 10 mm at f/2.8, with a half field of 31.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.9677 | 0.8261 | 1.72916 / 54.7 | element 1 |
| 2 | 6.1374 | 0.4058 | air |  |
| 3 | -9.5332 | 0.7246 | 1.617 / 62.8 | element 2 |
| 4 | -4.6128 | 0.2899 | 1.84666 / 23.9 | element 3 |
| 5 | 22.6623 | 0.3085 | air |  |
| 6 | infinity | 0.1668 | air | stop |
| 7 | 5.5458 | 0.7536 | 1.5927 / 35.3 | element 4 |
| 8 | -5.0312 | 1.3095 | air |  |
| 9 | -1.9877 | 0.2899 | 1.6516 / 58.6 | element 5 |
| 10 | -4.3896 | 4.722044 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 10 has lost its minus sign. The focal length then
  follows.
- The table was read by an AI from the text of the patent and traced before it was taken.
