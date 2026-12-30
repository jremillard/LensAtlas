# Camera lens with inner focusing, 51.5 mm, f/1.86

- lens: US8643960B2/embodiment-5
- source: US8643960B2
- example: Embodiment 5, in text.md
- type: camera lens, prime
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 51.5
- f_number: 1.86
- half_field_deg: 15.32 to None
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
| 1 | infinity | 51.5 | 1.86 | 15.32 | 1.697 | 12.49 |
| 2 | 2022.4 | 51.5 | 1.86 | not given | 2.449 | 11.738 |
| 3 | 380.96 | 51.5 | 1.86 | not given | 6.044 | 8.143 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.046 | 6.11 | 1.83481 / 42.72 | element 1 |
| 2 | -186.955 | 0.4 | air |  |
| 3 | 23.827 | 3.8 | 1.91082 / 35.25 | element 2 |
| 4 | 63.373 | 0.869 | air |  |
| 5 | 279.97 | 0.9 | 1.72825 / 28.32 | element 3 |
| 6 | 16.451 | 6.076 | air |  |
| 7 | -109.125 | 0.8 | 1.8061 / 33.27 | element 4 |
| 8 | 109.615 | 4.012 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 30.286 | 0.7 | 1.84666 / 23.78 | element 5 |
| 11 | 18.621 | 6.198 | 1.83481 / 42.72 | element 6 |
| 12 | -85.512 | d12 | air |  |
| 13 | -108.934 | 0.7 | 1.62041 / 60.34 | element 7 |
| 14 | 20.396 | d14 | air |  |
| 15 | 38.631 | 7 | 1.72916 / 54.67 | element 8 |
| 16 | -31.774 | 6.327 | air |  |
| 17 | -22.412 | 1.269 | 1.80518 / 25.46 | element 9 |
| 18 | -45.176 | 5 | air |  |
| 19 | infinity | 2 | 1.5168 / 64.2 | filter |
| 20 | infinity | 9.15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 0.206 | printed | the table of Embodiment 5 |
| bf_1 | paraxial image distance from the last surface | position 1 | 9.15 | mm | 0.075 | printed | the table of Embodiment 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the spaces for focusing on near objects, but not the object distances. They are
  calculated so that the image stays in its place. The printed closest distance, 0.45 m from object
  to image, fits.
- F-number and focal length of positions 2 and 3 are those of position 1; the patent prints no
  others.
- The table was read by an AI from the text of the patent and traced before it was taken.
