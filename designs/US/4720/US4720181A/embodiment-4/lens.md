# Zoom lens, 16 elements, 8.6 to 50.4 mm, f/1.23 to 1.41

- lens: US4720181A/embodiment-4
- source: US4720181A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.6 to 50.4
- f_number: 1.23 to 1.41
- half_field_deg: 25.5 to 4.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Large aperature ratio zoom lens
system". It has 16 elements with spherical surfaces only. The focal length is 8.6 to 50.4 mm at
f/1.23 to 1.41, with a half field of 25.5 to 4.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 8.6 | 1.23 | 25.5 | 1 | 24.712 | 2.381 | 6.686759 |
| 2 | 20 | not given | not given | 14.425 | 9.026 | 4.643 | 6.686231 |
| 3 | 50.4 | 1.41 | 4.65 | 23.293 | 2.8 | 2 | 6.686953 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.993 | 1.6 | 1.80518 / 25.43 | element 1 |
| 2 | 34.13 | 7.95 | 1.5168 / 64.12 | element 2 |
| 3 | -194.563 | 0.1 | air |  |
| 4 | 34.699 | 5.3 | 1.691 / 54.75 | element 3 |
| 5 | 249.493 | d5 | air |  |
| 6 | 504.405 | 0.9 | 1.78831 / 47.32 | element 4 |
| 7 | 13.471 | 3.55 | air |  |
| 8 | -18.299 | 0.9 | 1.717 / 47.86 | element 5 |
| 9 | 13.885 | 3.55 | 1.80518 / 25.43 | element 6 |
| 10 | -150.996 | d10 | air |  |
| 11 | -23.108 | 0.9 | 1.744 / 44.93 | element 7 |
| 12 | -291.284 | d12 | air |  |
| 13 | -78.268 | 2.8 | 1.67 / 57.07 | element 8 |
| 14 | -23.59 | 0.1 | air |  |
| 15 | 54.287 | 3.4 | 1.67 / 57.07 | element 9 |
| 16 | -54.287 | 0.5 | air |  |
| 17 | infinity | 7 | 1.5168 / 64.12 | element 10 |
| 18 | infinity | 2.5 | air |  |
| 19 | infinity | 5 | air | stop |
| 20 | 27.695 | 3.7 | 1.691 / 54.75 | element 11 |
| 21 | -142.376 | 3.1 | air |  |
| 22 | -24.051 | 1.2 | 1.80518 / 25.43 | element 12 |
| 23 | -383.524 | 8.8 | air |  |
| 24 | 48.846 | 3.4 | 1.691 / 54.75 | element 13 |
| 25 | -34.965 | 0.1 | air |  |
| 26 | 21.856 | 1 | 1.80518 / 25.43 | element 14 |
| 27 | 11.794 | 2.5 | air |  |
| 28 | 18.081 | 3.3 | 1.691 / 54.75 | element 15 |
| 29 | -152.333 | 5 | air |  |
| 30 | infinity | 4 | 1.5168 / 64.12 | element 16 |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.6 | mm | 0.0344 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 50.4 | mm | 0.202 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance is not printed. The printed total length, 116.9 mm, gives 6.66 mm behind the
  last surface; calculated: 6.69 mm.
- The last plate stands for the filter and face plate of the video camera.
- The printed exit pupil position is -597 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
