# Telephoto lens with image stabilizer, 11 elements, 157 mm, f/2.88

- lens: US6512633B2/embodiment-14
- source: US6512633B2
- example: Embodiment 14, in text.md
- type: camera lens
- elements: 11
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
compensate the shaking of the hand. 11 elements, all surfaces spherical.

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

| position | focal length | object distance | F-number | d15 | d23 |
|---|---|---|---|---|---|
| 1 | 157 | infinity | 2.88 | 21.8 | 51.4335 |
| 2 | not given | 1314.07 | not given | 1.4 | 71.834 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.399 | 7.5 | 1.49310 / 83.58 | element 1 |
| 2 | 2192.502 | 0.2 | air |  |
| 3 | 43.881 | 8 | 1.49310 / 83.58 | element 2 |
| 4 | 93.044 | 0.2 | air |  |
| 5 | 41.242 | 6.2 | 1.72000 / 52.14 | element 3 |
| 6 | 70.249 | 1.5 | air |  |
| 7 | 82.442 | 4.3 | 1.72100 / 33.40 | element 4 |
| 8 | 26.831 | 20.8 | air |  |
| 9 | infinity | 1.4 | air | stop |
| 10 | 249.433 | 3.2 | 1.75520 / 27.51 | element 5 |
| 11 | -45.174 | 2.4 | 1.71060 / 43.25 | element 6 |
| 12 | 89.45 | 5.6 | air |  |
| 13 | -150.988 | 2.4 | 1.58144 / 40.89 | element 7 |
| 14 | 59.386 | 9.1 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 247.106 | 4.8 | 1.48749 / 70.44 | element 8 |
| 17 | -90.068 | 0.1 | air |  |
| 18 | 60.802 | 5 | 1.85000 / 40.04 | element 9 |
| 19 | 1646.551 | 7.6 | air |  |
| 20 | -55.146 | 2 | 1.71736 / 29.42 | element 10 |
| 21 | 89.388 | 14.8 | air |  |
| 22 | -2450.2 | 5.6 | 1.69680 / 56.47 | element 11 |
| 23 | -47.024 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 157 | mm | 0.628 | printed | table of embodiment 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a wrong number for a surface in this table ("n18" for r18 and "r21" for r23).
  The order of the lines shows the right one.
- Surface 15 is a plate with a hole that restricts the light, not the aperture stop.
- The near setting and its object distance are told in the text (1.5 m from the object to the film).
- For compensation of hand shake a part of the second lens group moves sideways. The table gives the
  centered place.
- The F-number of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
