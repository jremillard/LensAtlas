# Telephoto lens with image stabilizer, 12 elements, 157 mm, f/2.88

- lens: US6512633B2/embodiment-15
- source: US6512633B2
- example: Embodiment 15, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 157.0
- f_number: 2.88
- wavelength_um: 0.5876
- reading: AI

## Description

A fast telephoto lens by Minolta for a 35 mm camera. A lens group inside moves sideways to
compensate the shaking of the hand. 12 elements, all surfaces spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | object distance | F-number | d15 | d25 |
|---|---|---|---|---|---|
| 1 | 157 | infinity | 2.88 | 15.085 | 49.801 |
| 2 | not given | 1821.11 | not given | 0.015 | 64.8702 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.108 | 7.405 | 1.49310 / 83.58 | element 1 |
| 2 | 1051.381 | 0.235 | air |  |
| 3 | 43.366 | 8.093 | 1.49310 / 83.58 | element 2 |
| 4 | 94.712 | 0.267 | air |  |
| 5 | 42.607 | 6.159 | 1.72000 / 52.14 | element 3 |
| 6 | 69.635 | 1.538 | air |  |
| 7 | 90.496 | 4.338 | 1.72100 / 33.40 | element 4 |
| 8 | 27.202 | 20.823 | air |  |
| 9 | infinity | 1.4 | air | stop |
| 10 | 226.362 | 3.237 | 1.75520 / 27.51 | element 5 |
| 11 | -45.184 | 2.428 | 1.71060 / 43.25 | element 6 |
| 12 | 80.473 | 5.568 | air |  |
| 13 | -166.348 | 2.428 | 1.58144 / 40.89 | element 7 |
| 14 | 60.769 | 8.888 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 57.24 | 7.271 | 1.48749 / 70.44 | element 8 |
| 17 | -61.712 | 0.47 | air |  |
| 18 | 146.306 | 2.874 | 1.82050 / 45.43 | element 9 |
| 19 | -1705.001 | 6.401 | air |  |
| 20 | -38.081 | 2.128 | 1.82050 / 45.43 | element 10 |
| 21 | -158.895 | 10.712 | air |  |
| 22 | 328.386 | 2.471 | 1.71736 / 29.42 | element 11 |
| 23 | 102.985 | 3.885 | air |  |
| 24 | -221.097 | 4.976 | 1.69680 / 56.47 | element 12 |
| 25 | -40.486 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 157 | mm | 0.628 | printed | table of embodiment 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a wrong number for a surface in this table ("r8" twice, the second is r9). The
  order of the lines shows the right one.
- Surface 15 is a plate with a hole that restricts the light, not the aperture stop.
- The near setting and its object distance are told in the text (2.0 m from the object to the film).
- For compensation of hand shake a part of the second lens group moves sideways. The table gives the
  centered place.
- The F-number of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
