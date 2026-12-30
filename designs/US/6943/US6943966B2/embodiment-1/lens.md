# Endoscope objective with close focus by a moving lens group, f = 1.6 mm, embodiment 1

- lens: US6943966B2/embodiment-1
- source: US6943966B2
- example: Embodiment 1, table 1 in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.456 to 1.6
- wavelength_um: 0.5876
- reading: AI

## Description

A endoscope objective by Olympus Corporation from the patent "Optical component and image pick-up
device using the same". It has 6 elements with spherical surfaces only. The focal length is 1.456 to
1.6 mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d5 | d7 | d12 | d13 |
|---|---|---|---|---|---|---|
| 1 | 1.6 | 12 | 0.8472 | 0.1553 | 0 | 0.0001288414 |
| 2 | 1.456 | 2.5 | 0.653 | 0.3495 | 0.0627 | 8.54021e-05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4466 | 1.883 / 40.78 | element 1 |
| 2 | 0.9795 | 0.728 | air |  |
| 3 | 3.8831 | 2.058 | 1.7725 / 49.6 | element 2 |
| 4 | -2.2328 | 0.0971 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | infinity | 0.6019 | 1.883 / 40.76 | element 3 |
| 7 | -2.2328 | d7 | air |  |
| 8 | -4.8539 | 1.262 | 1.6968 / 55.53 | element 4 |
| 9 | -1.4018 | 0.2718 | 1.84666 / 23.78 | element 5 |
| 10 | 969.8029 | 1.482 | air |  |
| 11 | infinity | 1 | 1.52287 / 59.89 | element 6 |
| 12 | infinity | d12 | air |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.6 | mm | 0.0064 | printed | Embodiment 1, table 1 in text.md |
| f_2 | focal length | position 2 | 1.456 | mm | 0.00582 | printed | Embodiment 1, table 1 in text.md |
| image_1 | image distance | from the last surface, position 1 | 0 | mm | 0.01 | printed | table 1 in text.md |
| image_2 | image distance | from the last surface, position 2 | 0 | mm | 0.01 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 1 is the normal working distance, position 2 the close one. A small lens group is moved
  between them by a magnet.
- The table was read by an AI from the text of the patent and traced before it was taken.
