# Camera lens with inner focusing, 51.3 mm, f/1.85

- lens: US9116286B2/embodiment-2
- source: US9116286B2
- example: Embodiment 2, in text.md
- type: camera lens, prime
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 51.3
- f_number: 1.85
- half_field_deg: 15.43 to None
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
| 1 | infinity | 51.3 | 1.85 | 15.43 | 1.796 | 11.829 |
| 2 | 2149 | 51.3 | 1.85 | not given | 2.63 | 10.994 |
| 3 | 381.86 | 51.3 | 1.85 | not given | 6.599 | 7.027 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.8799 | 4.8446 | 1.83481 / 42.72 | element 1 |
| 2 | -275.016 | 0.4 | air |  |
| 3 | 23.3824 | 3.6557 | 1.91082 / 35.25 | element 2 |
| 4 | 55.6626 | 1.0221 | air |  |
| 5 | 263.1267 | 0.9 | 1.72825 / 28.32 | element 3 |
| 6 | 15.5392 | 6.1331 | air |  |
| 7 | -140.202 | 0.8 | 1.8061 / 33.27 | element 4 |
| 8 | 67.9694 | 4.575 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 30.4655 | 0.7 | 1.84666 / 23.78 | element 5 |
| 11 | 18.0217 | 4.7707 | 1.83481 / 42.72 | element 6 |
| 12 | -80.3201 | d12 | air |  |
| 13 | -142.554 | 0.7 | 1.62041 / 60.34 | element 7 |
| 14 | 20.3958 | d14 | air |  |
| 15 | 46.8341 | 6.215 | 1.72916 / 54.67 | element 8 |
| 16 | -33.8583 | 7.8104 | air |  |
| 17 | -25.3869 | 2 | 1.80518 / 25.46 | element 9 |
| 18 | -38.0301 | 5 | air |  |
| 19 | infinity | 2 | 1.5168 / 64.2 | filter |
| 20 | infinity | 9.15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.3 | mm | 0.205 | printed | the table of Embodiment 2 |
| bf_1 | paraxial image distance from the last surface | position 1 | 9.15 | mm | 0.059 | printed | the table of Embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the spaces for focusing on near objects, but not the object distances. They are
  calculated so that the image stays in its place. The printed closest distance, 0.45 m from object
  to image, fits.
- F-number and focal length of positions 2 and 3 are those of position 1; the patent prints no
  others.
- The table was read by an AI from the text of the patent and traced before it was taken.
