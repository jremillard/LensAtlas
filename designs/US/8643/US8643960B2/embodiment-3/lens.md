# Camera lens with inner focusing, 51.5 mm, f/1.82

- lens: US8643960B2/embodiment-3
- source: US8643960B2
- example: Embodiment 3, in text.md
- type: camera lens, prime
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 51.5
- f_number: 1.82
- half_field_deg: 15.47 to None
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
| 1 | infinity | 51.5 | 1.82 | 15.47 | 1.848 | 11.703 |
| 2 | 2098.1 | 51.5 | 1.82 | not given | 2.63 | 10.921 |
| 3 | 386.6 | 51.5 | 1.82 | not given | 6.351 | 7.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.8102 | 4.309 | 1.83481 / 42.72 | element 1 |
| 2 | -452.937 | 0.4 | air |  |
| 3 | 21.8756 | 4.7469 | 1.83481 / 42.72 | element 2 |
| 4 | 55.4151 | 0.6764 | air |  |
| 5 | 115.5343 | 0.9 | 1.72825 / 28.32 | element 3 |
| 6 | 15.6 | 5.9799 | air |  |
| 7 | -205.84 | 0.8 | 1.72825 / 28.32 | element 4 |
| 8 | 62.0173 | 4.3755 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 30.2706 | 0.8 | 1.84666 / 23.78 | element 5 |
| 11 | 18.0769 | 4.3873 | 1.91082 / 35.25 | element 6 |
| 12 | -213.59 | d12 | air |  |
| 13 | -183.06 | 0.7 | 1.603 / 65.44 | element 7 |
| 14 | 18.3813 | d14 | air |  |
| 15 | 45.236 | 5.9633 | 1.72916 / 54.67 | element 8 |
| 16 | -26.4721 | 2.5 | air |  |
| 17 | -24.6338 | 1.8 | 1.80809 / 22.76 | element 9 |
| 18 | -46.3537 | 5 | air |  |
| 19 | infinity | 2 | 1.5168 / 64.2 | filter |
| 20 | infinity | 13.0843 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 0.206 | printed | the table of Embodiment 3 |
| bf_1 | paraxial image distance from the last surface | position 1 | 13.0843 | mm | 0.0523 | printed | the table of Embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the spaces for focusing on near objects, but not the object distances. They are
  calculated so that the image stays in its place. The printed closest distance, 0.45 m from object
  to image, fits.
- F-number and focal length of positions 2 and 3 are those of position 1; the patent prints no
  others.
- The table was read by an AI from the text of the patent and traced before it was taken.
