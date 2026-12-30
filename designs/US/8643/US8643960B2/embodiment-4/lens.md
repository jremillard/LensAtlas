# Camera lens with inner focusing, 48.24 mm, f/1.73

- lens: US8643960B2/embodiment-4
- source: US8643960B2
- example: Embodiment 4, in text.md
- type: camera lens, prime
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 48.24
- f_number: 1.73
- half_field_deg: 16.47 to None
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
| 1 | infinity | 48.24 | 1.73 | 16.47 | 1.812 | 10.432 |
| 2 | 2018.3 | 48.24 | 1.73 | not given | 2.644 | 9.6 |
| 3 | 389.97 | 48.24 | 1.73 | not given | 6.257 | 5.987 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.2826 | 4.464 | 1.83481 / 42.72 | element 1 |
| 2 | -192.2554 | 0.4 | air |  |
| 3 | 20.982 | 4.7829 | 1.83481 / 42.72 | element 2 |
| 4 | 61.5185 | 0.704 | air |  |
| 5 | 145.3055 | 0.9 | 1.72825 / 28.32 | element 3 |
| 6 | 15.3594 | 6.375 | air |  |
| 7 | -98.5429 | 0.8 | 1.72825 / 28.32 | element 4 |
| 8 | 93.9972 | 4.0803 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 32.43 | 0.8 | 1.84666 / 23.78 | element 5 |
| 11 | 19.1853 | 4.408 | 1.91082 / 35.25 | element 6 |
| 12 | -127.8255 | d12 | air |  |
| 13 | -224.6075 | 0.7 | 1.603 / 65.44 | element 7 |
| 14 | 18.9466 | d14 | air |  |
| 15 | 40.7832 | 6.86337 | 1.72916 / 54.67 | element 8 |
| 16 | -26.8509 | 2.5703 | air |  |
| 17 | -24.1492 | 0.95 | 1.80809 / 22.76 | element 9 |
| 18 | -47.7157 | 5 | air |  |
| 19 | infinity | 2 | 1.5168 / 64.2 | filter |
| 20 | infinity | 11.8133 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 48.24 | mm | 0.193 | printed | the table of Embodiment 4 |
| bf_1 | paraxial image distance from the last surface | position 1 | 11.8133 | mm | 0.0473 | printed | the table of Embodiment 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the spaces for focusing on near objects, but not the object distances. They are
  calculated so that the image stays in its place. The printed closest distance, 0.45 m from object
  to image, fits.
- F-number and focal length of positions 2 and 3 are those of position 1; the patent prints no
  others.
- The table was read by an AI from the text of the patent and traced before it was taken.
