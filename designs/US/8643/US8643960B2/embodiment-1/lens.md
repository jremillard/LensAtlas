# Camera lens with inner focusing, 51.5 mm, f/1.81

- lens: US8643960B2/embodiment-1
- source: US8643960B2
- example: Embodiment 1, in text.md
- type: camera lens, prime
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 51.5
- f_number: 1.81
- half_field_deg: 15.41 to None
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
| 1 | infinity | 51.5 | 1.81 | 15.41 | 1.502 | 12.915 |
| 2 | 2174.6 | 51.5 | 1.81 | not given | 2.219 | 12.199 |
| 3 | 392.58 | 51.5 | 1.81 | not given | 5.589 | 8.829 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.1515 | 5.2207 | 1.83481 / 42.72 | element 1 |
| 2 | -237.5887 | 0.4 | air |  |
| 3 | 22.5541 | 4.187 | 1.83481 / 42.72 | element 2 |
| 4 | 62.9964 | 0.9458 | air |  |
| 5 | 353.7688 | 0.9 | 1.72825 / 28.32 | element 3 |
| 6 | 16.2995 | 5.8298 | air |  |
| 7 | -223.82 | 0.8 | 1.72825 / 28.32 | element 4 |
| 8 | 58.8652 | 4.4211 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 35.1152 | 0.8 | 1.84666 / 23.78 | element 5 |
| 11 | 18.5361 | 4.562 | 1.91082 / 35.25 | element 6 |
| 12 | -85.6043 | d12 | air |  |
| 13 | -1338.66 | 0.7 | 1.603 / 65.44 | element 7 |
| 14 | 17.2722 | d14 | air |  |
| 15 | 46.1315 | 5.8712 | 1.72916 / 54.67 | element 8 |
| 16 | -33.7985 | 1.5218 | air |  |
| 17 | -48.8753 | 1.8 | 1.80809 / 22.76 | element 9 |
| 18 | -125.8764 | 5 | air |  |
| 19 | infinity | 2 | 1.5168 / 64.2 | filter |
| 20 | infinity | 11.5801 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 0.206 | printed | the table of Embodiment 1 |
| bf_1 | paraxial image distance from the last surface | position 1 | 11.5801 | mm | 0.0463 | printed | the table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the spaces for focusing on near objects, but not the object distances. They are
  calculated so that the image stays in its place. The printed closest distance, 0.45 m from object
  to image, fits.
- F-number and focal length of positions 2 and 3 are those of position 1; the patent prints no
  others.
- The table was read by an AI from the text of the patent and traced before it was taken.
