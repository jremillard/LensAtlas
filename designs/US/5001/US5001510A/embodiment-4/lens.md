# Camera lens, 3 elements, 109.6 mm, f/13.5

- lens: US5001510A/embodiment-4
- source: US5001510A
- example: Embodiment 4 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 109.6
- f_number: 13.5
- magnification: -0.9614
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Taking system for TV image". It has 3
elements with spherical surfaces only. The focal length is 109.6 mm at f/13.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 186.3 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 96.4.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.8011 | 1.51633 / 64.15 | plane plate |
| 2 | infinity | 3.0409 | air |  |
| 3 | infinity | 4.2572 | 1.51633 / 64.15 | plane plate |
| 4 | infinity | 6.3858 | air |  |
| 5 | 49.9445 | 6.0817 | 1.72916 / 54.68 | element 1 |
| 6 | -927.8329 | 12.6956 | air |  |
| 7 | -54.7475 | 2.1286 | 1.6727 / 32.1 | element 2 |
| 8 | 54.7475 | 1.5204 | air |  |
| 9 | infinity | 11.1751 | air | stop |
| 10 | 927.8329 | 6.0817 | 1.72916 / 54.68 | element 3 |
| 11 | -49.9445 | 3.0409 | air |  |
| 12 | infinity | 189.368 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 109.6 | mm | 0.438 | printed | Embodiment 4 in text.md |
| image | distance from the last surface to the image |  | 189.4 | mm | 0.76 | printed | l_2 of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 189.4 for the distance from the last surface to the image; the table gives
  189.37.
- The table was read by an AI from the text of the patent and traced before it was taken.
