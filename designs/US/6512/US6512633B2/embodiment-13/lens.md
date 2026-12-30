# Telephoto lens with image stabilizer, 11 elements, 235 mm, f/2.88

- lens: US6512633B2/embodiment-13
- source: US6512633B2
- example: Embodiment 13, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 235.0
- f_number: 2.88
- wavelength_um: 0.5876
- reading: AI

## Description

A fast telephoto lens by Minolta for a 35 mm camera. A lens group inside moves sideways to
compensate the shaking of the hand. 11 elements, all surfaces spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | object distance | F-number | d11 | d17 | d23 |
|---|---|---|---|---|---|---|
| 1 | 235 | infinity | 2.88 | 2.096 | 20.5 | 58.0009 |
| 2 | not given | 1781.19 | not given | 13.016 | 9.579 | 58.004 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.674 | 15 | 1.49310 / 83.58 | element 1 |
| 2 | -463.495 | 0.5 | air |  |
| 3 | 108.096 | 8 | 1.49310 / 83.58 | element 2 |
| 4 | 372.438 | 0.5 | air |  |
| 5 | 71.928 | 8 | 1.72000 / 52.14 | element 3 |
| 6 | 156.279 | 5 | air |  |
| 7 | -641.461 | 4 | 1.72100 / 33.40 | element 4 |
| 8 | 51.736 | 21.617 | air |  |
| 9 | 267.87 | 5 | 1.71736 / 29.42 | element 5 |
| 10 | -502.119 | 3 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 293.068 | 6 | 1.75520 / 27.51 | element 6 |
| 13 | -59.485 | 2.5 | 1.70154 / 41.15 | element 7 |
| 14 | 66.17 | 8.5 | air |  |
| 15 | -81.921 | 3.5 | 1.64769 / 33.88 | element 8 |
| 16 | -735.375 | 4 | air |  |
| 17 | infinity | d17 | air |  |
| 18 | -173.588 | 8 | 1.48749 / 70.44 | element 9 |
| 19 | -60.294 | 25 | air |  |
| 20 | -46.053 | 4 | 1.72342 / 37.88 | element 10 |
| 21 | -65.968 | 0.1 | air |  |
| 22 | 260.639 | 6 | 1.72000 / 50.31 | element 11 |
| 23 | -165.087 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 235 | mm | 0.94 | printed | table of embodiment 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 17 is a plate with a hole that restricts the light, not the aperture stop.
- The last thicknesses and the last glass of the table carry the numbers of earlier lines (d19, d20,
  N10). Their order is clear.
- The near setting and its object distance are told in the text (2.0 m from the object to the film).
- For compensation of hand shake a part of the second lens group moves sideways. The table gives the
  centered place.
- The F-number of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
