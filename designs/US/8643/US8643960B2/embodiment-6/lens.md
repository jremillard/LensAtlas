# Camera lens with inner focusing, 51.5 mm, f/1.82

- lens: US8643960B2/embodiment-6
- source: US8643960B2
- example: Embodiment 6, in text.md
- type: camera lens, prime
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 51.5
- f_number: 1.82
- half_field_deg: 15.55 to None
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
| 1 | infinity | 51.5 | 1.82 | 15.55 | 2.469 | 10.119 |
| 2 | 1983.4 | 51.5 | 1.82 | not given | 3.218 | 9.37 |
| 3 | 386.27 | 51.5 | 1.82 | not given | 6.784 | 5.806 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.5436 | 4.5381 | 1.83481 / 42.72 | element 1 |
| 2 | 179.2518 | 0.4 | air |  |
| 3 | 22.498 | 3.6003 | 1.83481 / 42.72 | element 2 |
| 4 | 42.4882 | 0.9115 | air |  |
| 5 | 64.4851 | 0.9 | 1.72825 / 28.32 | element 3 |
| 6 | 14.8938 | 6.2808 | air |  |
| 7 | -700 | 0.8 | 1.72825 / 28.32 | element 4 |
| 8 | 63.9398 | 4.4972 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 26.7105 | 0.8 | 1.84666 / 23.78 | element 5 |
| 11 | 15.2311 | 4.9795 | 1.91082 / 35.25 | element 6 |
| 12 | 952.6522 | d12 | air |  |
| 13 | -73.1046 | 0.7 | 1.603 / 65.44 | element 7 |
| 14 | 18.3813 | d14 | air |  |
| 15 | 42.9853 | 7 | 1.72916 / 54.67 | element 8 |
| 16 | -24.2634 | 2.8527 | air |  |
| 17 | -20.8317 | 1.8 | 1.80809 / 22.76 | element 9 |
| 18 | -34.3598 | 5 | air |  |
| 19 | infinity | 2 | 1.5168 / 64.2 | filter |
| 20 | infinity | 13.8539 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.5 | mm | 0.206 | printed | the table of Embodiment 6 |
| bf_1 | paraxial image distance from the last surface | position 1 | 13.8539 | mm | 0.13 | printed | the table of Embodiment 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the spaces for focusing on near objects, but not the object distances. They are
  calculated so that the image stays in its place. The printed closest distance, 0.45 m from object
  to image, fits.
- F-number and focal length of positions 2 and 3 are those of position 1; the patent prints no
  others.
- The table was read by an AI from the text of the patent and traced before it was taken.
