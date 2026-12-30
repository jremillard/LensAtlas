# Projector zoom lens, 11 elements, 48.1 to 72 mm, f/2.3 to 2.9

- lens: US6075653A/lens-table-2
- source: US6075653A
- example: Embodiment 2
- type: zoom projection lens
- elements: 12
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
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | focal length | F-number | d4 | d10 | d13 | bf |
|---|---|---|---|---|---|---|---|
| 1 | 2400 | 48.1 | 2.3 | 12.554 | 13.021 | 15.345 | 17.50238 |
| 2 | 2400 | 60 | 2.6 | 7.167 | 23.655 | 10.1 | 17.44947 |
| 3 | 2400 | 72 | 2.9 | 3.469 | 34.393 | 3.059 | 17.40644 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 152.866 | 2 | 1.5168 / 64.2 | element 1 |
| 2 | 40.191 | 8.2 | air |  |
| 3 | -49.693 | 2 | 1.48749 / 70.44 | element 2 |
| 4 | 179.593 | d4 | air |  |
| 5 | -730.648 | 5 | 1.7725 / 49.62 | element 3 |
| 6 | -65.073 | 0.9 | air |  |
| 7 | 54.348 | 8.1 | 1.7725 / 49.62 | element 4 |
| 8 | -58.417 | 2 | 1.84666 / 23.78 | element 5 |
| 9 | -172.569 | 8.7 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -56.362 | 2 | 1.7995 / 42.34 | element 6 |
| 12 | 33.419 | 5.2 | 1.80518 / 25.46 | element 7 |
| 13 | 134.714 | d13 | air |  |
| 14 | -133.987 | 2 | 1.84666 / 23.78 | element 8 |
| 15 | 73.412 | 11.6 | 1.48749 / 70.44 | element 9 |
| 16 | -46.534 | 0.2 | air |  |
| 17 | 192.786 | 8.8 | 1.62299 / 58.12 | element 10 |
| 18 | -86.048 | 0.2 | air |  |
| 19 | 77.227 | 9.3 | 1.62299 / 58.12 | element 11 |
| 20 | -363.873 | 0 | air |  |
| 21 | infinity | 44 | 1.5168 / 64.2 | prism |
| 22 | infinity | bf | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 48.1 | mm | 0.25 | printed | lens data of embodiment 2 |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens data of embodiment 2 |
| f_3 | focal length | position 3 | 72 | mm | 0.288 | printed | lens data of embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: the text says that the picture is 2.4 m from the front end of the lens in all
  embodiments.
- The table prints no distance between the lens and the prism behind it. It is set to 0. The focal
  length does not depend on it.
- The table was read by an AI from the text of the patent and traced before it was taken.
