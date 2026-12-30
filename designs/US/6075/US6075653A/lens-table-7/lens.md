# Projector zoom lens, 13 elements, 48.1 to 72 mm, f/2.3 to 2.9

- lens: US6075653A/lens-table-7
- source: US6075653A
- example: Embodiment 7
- type: zoom projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 48.1 to 72
- f_number: 2.3 to 2.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a liquid crystal projector with a color-mixing prism, by Nittoh Kogaku. The light
runs from the screen to the panel in this table. Four groups: negative, positive, negative,
positive; the first stays in place.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | focal length | F-number | d6 | d12 | d15 | d17 | bf |
|---|---|---|---|---|---|---|---|---|
| 1 | 2400 | 48.1 | 2.3 | 14.386 | 3.568 | 4.025 | 12.562 | 19.42334 |
| 2 | 2400 | 60 | 2.6 | 7.514 | 10.944 | 7.698 | 8.385 | 19.36711 |
| 3 | 2400 | 72 | 2.9 | 2.4 | 14.633 | 14.35 | 3.158 | 19.43483 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.726 | 5.6 | 1.7552 / 27.53 | element 1 |
| 2 | -260.432 | 0.2 | air |  |
| 3 | 84.578 | 2.8 | 1.48749 / 70.44 | element 2 |
| 4 | 24.744 | 9 | air |  |
| 5 | -42.886 | 2 | 1.65844 / 50.85 | element 3 |
| 6 | -378.53 | d6 | air |  |
| 7 | 68.04 | 7.5 | 1.717 / 47.98 | element 4 |
| 8 | -28.581 | 2 | 1.84666 / 23.78 | element 5 |
| 9 | -74.342 | 0.2 | air |  |
| 10 | 111.679 | 3.4 | 1.7859 / 43.93 | element 6 |
| 11 | -1320.455 | 6.8 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -1171.433 | 5.3 | 1.84666 / 23.78 | element 7 |
| 14 | -30.248 | 2 | 1.60342 / 38.01 | element 8 |
| 15 | 169.168 | d15 | air |  |
| 16 | -35.84 | 2 | 1.58144 / 40.89 | element 9 |
| 17 | 171.552 | d17 | air |  |
| 18 | -95.333 | 2 | 1.84666 / 23.78 | element 10 |
| 19 | 54.919 | 11.5 | 1.48749 / 70.44 | element 11 |
| 20 | -43.377 | 0.2 | air |  |
| 21 | 124.687 | 8.6 | 1.62041 / 60.34 | element 12 |
| 22 | -111.31 | 0.2 | air |  |
| 23 | 75.914 | 9.3 | 1.72342 / 37.99 | element 13 |
| 24 | -380.591 | 0 | air |  |
| 25 | infinity | 44 | 1.5168 / 64.2 | prism |
| 26 | infinity | bf | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 48.1 | mm | 0.25 | printed | lens data of embodiment 7 |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens data of embodiment 7 |
| f_3 | focal length | position 3 | 72 | mm | 0.288 | printed | lens data of embodiment 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: the text says that the picture is 2.4 m from the front end of the lens in all
  embodiments.
- The table prints no distance between the lens and the prism behind it. It is set to 0. The focal
  length does not depend on it.
- The wide end comes out at 48.30 mm for the printed 48.1 mm, 0.4 % off. All embodiments of the
  patent are 0.2 to 0.4 % longer there than printed, and the image distance is nearly the same at
  all positions, so the table is taken as right.
- The table was read by an AI from the text of the patent and traced before it was taken.
