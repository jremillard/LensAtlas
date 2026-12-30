# Endoscope objective with close focus by a moving lens group, f = 1.75 mm, embodiment 4

- lens: US6943966B2/embodiment-4
- source: US6943966B2
- example: Embodiment 4, table 4 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.75 to 1.753
- wavelength_um: 0.5876
- reading: AI

## Description

A endoscope objective by Olympus Corporation from the patent "Optical component and image pick-up
device using the same". It has 5 elements with spherical surfaces only. The focal length is 1.75 to
1.753 mm. The table gives 2 positions.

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

| position | focal length | object distance | d5 | d8 | d10 | d11 |
|---|---|---|---|---|---|---|
| 1 | 1.75 | 12 | 1 | 1.9128 | 0 | -2.9774e-05 |
| 2 | 1.753 | 3.5 | 0.8 | 2.1128 | 0.2708 | -3.50127e-05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.46 | 1.883 / 40.78 | element 1 |
| 2 | 2 | 0.75 | air |  |
| 3 | 5.908 | 2.12 | 1.7725 / 49.6 | element 2 |
| 4 | -5 | 0.1 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 4 | 1.3 | 1.6968 / 55.53 | element 3 |
| 7 | -2 | 0.28 | 1.84666 / 23.78 | element 4 |
| 8 | -3 | d8 | air |  |
| 9 | infinity | 1.25 | 1.52287 / 59.89 | element 5 |
| 10 | infinity | d10 | air |  |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.75 | mm | 0.007 | printed | Embodiment 4, table 4 in text.md |
| f_2 | focal length | position 2 | 1.753 | mm | 0.00701 | printed | Embodiment 4, table 4 in text.md |
| image_1 | image distance | from the last surface, position 1 | 0 | mm | 0.01 | printed | table 4 in text.md |
| image_2 | image distance | from the last surface, position 2 | 0 | mm | 0.01 | printed | table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 1 is the normal working distance, position 2 the close one. A small lens group is moved
  between them by a magnet.
- The table was read by an AI from the text of the patent and traced before it was taken.
