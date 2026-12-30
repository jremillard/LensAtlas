# Camera lens with inner focusing, 53 mm, f/1.87

- lens: US9116286B2/embodiment-3
- source: US9116286B2
- example: Embodiment 3, in text.md
- type: camera lens, prime
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 53
- f_number: 1.87
- half_field_deg: 15.12 to None
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Sony. To focus, only one small lens group in the middle moves.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | infinity | 53 | 1.87 | 15.12 | 2.418 | 11.384 |
| 2 | 2257.3 | 53 | 1.87 | not given | 3.258 | 10.545 |
| 3 | 390.51 | 53 | 1.87 | not given | 7.488 | 6.315 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.1089 | 4.4589 | 1.83481 / 42.72 | element 1 |
| 2 | 860.7509 | 0.4 | air |  |
| 3 | 20.422 | 4.864 | 1.83481 / 42.72 | element 2 |
| 4 | 55.2644 | 0.3361 | air |  |
| 5 | 66.8698 | 0.9 | 1.72825 / 28.32 | element 3 |
| 6 | 14.8274 | 6.8027 | air |  |
| 7 | -970.474 | 0.8 | 1.72825 / 28.32 | element 4 |
| 8 | 49.3221 | 4.5853 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 28.105 | 0.8 | 1.84666 / 23.78 | element 5 |
| 11 | 17.0221 | 3.9726 | 1.91082 / 35.25 | element 6 |
| 12 | 454.2894 | d12 | air |  |
| 13 | -79.8991 | 0.7 | 1.603 / 65.44 | element 7 |
| 14 | 19.9883 | d14 | air |  |
| 15 | 43.4828 | 7 | 1.72916 / 54.67 | element 8 |
| 16 | -25.6466 | 2.5 | air |  |
| 17 | -21.9075 | 0.958 | 1.80809 / 22.76 | element 9 |
| 18 | -35.5597 | 5 | air |  |
| 19 | infinity | 2 | 1.5168 / 64.2 | filter |
| 20 | infinity | 13.6221 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 53 | mm | 0.212 | printed | the table of Embodiment 3 |
| bf_1 | paraxial image distance from the last surface | position 1 | 13.6221 | mm | 0.0545 | printed | the table of Embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the spaces for focusing on near objects, but not the object distances. They are
  calculated so that the image stays in its place. The printed closest distance, 0.45 m from object
  to image, fits.
- F-number and focal length of positions 2 and 3 are those of position 1; the patent prints no
  others.
- The table was read by an AI from the text of the patent and traced before it was taken.
