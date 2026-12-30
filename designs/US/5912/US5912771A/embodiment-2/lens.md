# Zoom lens, 9 elements, 4.61 to 13.2 mm, f/2.2 to 2.8

- lens: US5912771A/embodiment-2
- source: US5912771A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.61 to 13.2
- f_number: 2.2 to 2.8
- half_field_deg: 29.1 to 10.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 9
elements with spherical surfaces only. The focal length is 4.61 to 13.2 mm at f/2.2 to 2.8, with a
half field of 29.1 to 10.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 4.61 | 2.2 | 29.1 | 1.62 | 11.99 | 1.83 | -0.0045518 |
| 2 | 8 | 2.4 | 17.1 | 6.03 | 5.81 | 3.6 | -0.007808612 |
| 3 | 13.2 | 2.8 | 10.6 | 7.66 | 1.16 | 6.62 | -0.01078309 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.895 | 3.36 | 1.48749 / 70.2 | element 1 |
| 2 | -8144.253 | d2 | air |  |
| 3 | 14.322 | 1 | 1.804 / 46.6 | element 2 |
| 4 | 4.263 | 2.41 | air |  |
| 5 | -11.917 | 0.9 | 1.7725 / 49.6 | element 3 |
| 6 | 60.106 | 0.1 | air |  |
| 7 | 10.454 | 1.85 | 1.84666 / 23.8 | element 4 |
| 8 | 43.237 | d8 | air |  |
| 9 | infinity | 0.84 | air | stop |
| 10 | 23.595 | 1.64 | 1.804 / 46.6 | element 5 |
| 11 | -17.139 | 0.1 | air |  |
| 12 | 6.845 | 2.38 | 1.58913 / 61.2 | element 6 |
| 13 | -12.857 | 1 | 1.84666 / 23.8 | element 7 |
| 14 | 16.348 | 2.38 | air |  |
| 15 | 7.081 | 1 | 1.80518 / 25.4 | element 8 |
| 16 | 4.112 | 1.33 | air |  |
| 17 | 6.926 | 1.97 | 1.71736 / 29.5 | element 9 |
| 18 | 5026.014 | d18 | air |  |
| 19 | infinity | 3.3 | 1.51823 / 59 | filter or cover plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.61 | mm | 0.0184 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 8 | mm | 0.032 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 13.2 | mm | 0.0528 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the last surface, the end of the glass plate. The space in front of the plate
  changes between the positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
