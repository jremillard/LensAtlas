# Zoom lens, 16 elements, 8.62 to 50.2 mm, f/1.23 to 1.45

- lens: US4720181A/embodiment-2
- source: US4720181A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.62 to 50.2
- f_number: 1.23 to 1.45
- half_field_deg: 25.5 to 4.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Large aperature ratio zoom lens
system". It has 16 elements with spherical surfaces only. The focal length is 8.62 to 50.2 mm at
f/1.23 to 1.45, with a half field of 25.5 to 4.65 degrees. The table gives 3 positions.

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
| 1 | 8.62 | 1.23 | 25.5 | 1 | 20.282 | 3.265 | 6.480796 |
| 2 | 20 | not given | not given | 12.361 | 7.033 | 5.153 | 6.480632 |
| 3 | 50.2 | 1.45 | 4.65 | 19.747 | 2.9 | 1.9 | 6.480789 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.48 | 1.6 | 1.80518 / 25.43 | element 1 |
| 2 | 28.986 | 8 | 1.5168 / 64.12 | element 2 |
| 3 | -338.455 | 0.1 | air |  |
| 4 | 30.342 | 5.6 | 1.713 / 53.93 | element 3 |
| 5 | 220.457 | d5 | air |  |
| 6 | 357.143 | 0.8 | 1.7725 / 49.77 | element 4 |
| 7 | 11.261 | 3.6 | air |  |
| 8 | -16.26 | 0.8 | 1.691 / 54.75 | element 5 |
| 9 | 13.333 | 3.5 | 1.80518 / 25.43 | element 6 |
| 10 | -136.086 | d10 | air |  |
| 11 | -23.226 | 0.9 | 1.80741 / 31.59 | element 7 |
| 12 | -230.519 | d12 | air |  |
| 13 | -58.3 | 2.6 | 1.691 / 54.75 | element 8 |
| 14 | -22.541 | 0.1 | air |  |
| 15 | 51.308 | 3.4 | 1.691 / 54.75 | element 9 |
| 16 | -51.308 | 0.5 | air |  |
| 17 | infinity | 7 | 1.5168 / 64.12 | element 10 |
| 18 | infinity | 2.5 | air |  |
| 19 | infinity | 4 | air | stop |
| 20 | 30.868 | 3.7 | 1.691 / 54.75 | element 11 |
| 21 | -93.078 | 2.8 | air |  |
| 22 | -22.961 | 1.2 | 1.80518 / 25.43 | element 12 |
| 23 | -177.452 | 8.3 | air |  |
| 24 | 44.937 | 3.6 | 1.5725 / 57.54 | element 13 |
| 25 | -31.22 | 0.1 | air |  |
| 26 | 18.874 | 0.9 | 1.80518 / 25.43 | element 14 |
| 27 | 11.61 | 2.8 | air |  |
| 28 | 17.029 | 3.6 | 1.56883 / 56.04 | element 15 |
| 29 | -72.643 | 5 | air |  |
| 30 | infinity | 4 | 1.5168 / 64.12 | element 16 |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.62 | mm | 0.0345 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 50.2 | mm | 0.201 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance is not printed. The printed total length, 112.0 mm, gives 6.45 mm behind the
  last surface; calculated: 6.48 mm.
- The last plate stands for the filter and face plate of the video camera.
- The printed exit pupil position is -312 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
