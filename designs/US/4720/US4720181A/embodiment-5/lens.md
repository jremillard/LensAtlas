# Zoom lens, 15 elements, 8.62 to 67.1 mm, f/1.23 to 1.61

- lens: US4720181A/embodiment-5
- source: US4720181A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.62 to 67.1
- f_number: 1.23 to 1.61
- half_field_deg: 25.5 to 3.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Large aperature ratio zoom lens
system". It has 15 elements with spherical surfaces only. The focal length is 8.62 to 67.1 mm at
f/1.23 to 1.61, with a half field of 25.5 to 3.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 8.62 | 1.23 | 25.5 | 1 | 24.497 | 6.291 | 8.612771 |
| 2 | 28 | not given | not given | 19.038 | 5.173 | 7.577 | 8.611675 |
| 3 | 67.1 | 1.61 | 3.5 | 26.288 | 3.5 | 2 | 8.609255 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.387 | 1.9 | 1.80518 / 25.43 | element 1 |
| 2 | 39.688 | 8.9 | 1.5168 / 64.12 | element 2 |
| 3 | -133.487 | 0.1 | air |  |
| 4 | 35.911 | 6.2 | 1.713 / 53.93 | element 3 |
| 5 | 165.613 | d5 | air |  |
| 6 | 198.986 | 0.9 | 1.7725 / 49.77 | element 4 |
| 7 | 14.756 | 3.7 | air |  |
| 8 | -22.942 | 0.9 | 1.713 / 53.93 | element 5 |
| 9 | 14.799 | 3.5 | 1.80518 / 25.43 | element 6 |
| 10 | 1145.304 | d10 | air |  |
| 11 | -19.862 | 0.9 | 1.805 / 40.97 | element 7 |
| 12 | -125.775 | d12 | air |  |
| 13 | -107.517 | 3.1 | 1.713 / 53.93 | element 8 |
| 14 | -26.741 | 0.1 | air |  |
| 15 | 42.021 | 3.3 | 1.713 / 53.93 | element 9 |
| 16 | -300.84 | 2.5 | air |  |
| 17 | infinity | 6.5 | air | stop |
| 18 | 32.312 | 4.2 | 1.58913 / 61.41 | element 10 |
| 19 | -111.816 | 3.3 | air |  |
| 20 | -22.999 | 1.3 | 1.80518 / 25.43 | element 11 |
| 21 | -74.994 | 9.1 | air |  |
| 22 | 71.998 | 4.1 | 1.713 / 53.93 | element 12 |
| 23 | -32.871 | 0.1 | air |  |
| 24 | 18.932 | 1 | 1.78472 / 25.75 | element 13 |
| 25 | 10.635 | 2.4 | air |  |
| 26 | 12.253 | 4 | 1.61762 / 52.7 | element 14 |
| 27 | 54.315 | 5 | air |  |
| 28 | infinity | 4 | 1.5168 / 64.12 | element 15 |
| 29 | infinity | d29 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.62 | mm | 0.0345 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 67.1 | mm | 0.268 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 27 is printed as -54.315 and that of surface 10 as 11145.304. Read as
  +54.315 and 1145.304, all three focal lengths and the total length follow to 0.02 percent and the
  image stays in place; as printed the focal length is 6.36 mm and the image moves.
- The image distance is not printed. The printed total length, 121.4 mm, gives 8.61 mm behind the
  last surface; calculated: 8.61 mm.
- The last plate stands for the filter and face plate of the video camera.
- The printed exit pupil position is -462 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
