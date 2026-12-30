# Camera lens with inner focusing, 51.5 mm, f/1.84

- lens: US8643960B2/embodiment-2
- source: US8643960B2
- example: Embodiment 2, in text.md
- type: camera lens, prime
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 51.5
- f_number: 1.84
- half_field_deg: 15.42 to None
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
| 1 | infinity | 51.5 | 1.84 | 15.42 | 1.804 | 10.836 |
| 2 | 2077.2 | 51.5 | 1.84 | not given | 2.598 | 10.042 |
| 3 | 384.34 | 51.5 | 1.84 | not given | 6.351 | 6.289 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.3969 | 6.2609 | 1.83481 / 42.72 | element 1 |
| 2 | -227.646 | 0.4 | air |  |
| 3 | 22.2275 | 4.5373 | 1.83481 / 42.72 | element 2 |
| 4 | 61.9644 | 0.8239 | air |  |
| 5 | 213.9013 | 0.9 | 1.72825 / 28.32 | element 3 |
| 6 | 15.7669 | 6.2945 | air |  |
| 7 | -108.362 | 0.8 | 1.72825 / 28.32 | element 4 |
| 8 | 84.2155 | 4.4348 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 32.8654 | 0.8 | 1.84666 / 23.78 | element 5 |
| 11 | 18.5472 | 4.5781 | 1.91082 / 35.25 | element 6 |
| 12 | -110.767 | d12 | air |  |
| 13 | -228.318 | 0.7 | 1.603 / 65.44 | element 7 |
| 14 | 18.6759 | d14 | air |  |
| 15 | 39.4179 | 7 | 1.72916 / 54.67 | element 8 |
| 16 | -29.8753 | 4.6748 | air |  |
| 17 | -25.5175 | 1.8 | 1.80809 / 22.76 | element 9 |
| 18 | -61.8081 | 5 | air |  |
| 19 | infinity | 2 | 1.5168 / 64.2 | filter |
| 20 | infinity | 9.8561 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 0.206 | printed | the table of Embodiment 2 |
| bf_1 | paraxial image distance from the last surface | position 1 | 9.8561 | mm | 0.0394 | printed | the table of Embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the spaces for focusing on near objects, but not the object distances. They are
  calculated so that the image stays in its place. The printed closest distance, 0.45 m from object
  to image, fits.
- F-number and focal length of positions 2 and 3 are those of position 1; the patent prints no
  others.
- The table was read by an AI from the text of the patent and traced before it was taken.
