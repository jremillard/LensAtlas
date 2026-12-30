# Camera lens, 5 elements, 19.8 to 24.197 mm, f/5.5

- lens: US6898022B2/example-1
- source: US6898022B2
- example: Example 1 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 19.8 to 24.197
- f_number: 5.5
- wavelength_um: 0.5876
- reading: AI

## Description

One half of a pair of lenses for the camera head of a stereo endoscope. A lens group can be moved to
give both pictures exactly the same size; near the magnification -1 of this group the image stays in
focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.28.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d4 | d9 |
|---|---|---|---|
| 1 | 22 | 3.45 | 25.79367 |
| 2 | 19.8 | 5.09 | 24.31773 |
| 3 | 24.197 | 2.11 | 27.26747 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 9.26 | air | stop |
| 2 | -13.703 | 3.24 | 1.48749 / 70.23 | element 1 |
| 3 | 13.703 | 2.5 | 1.8061 / 40.92 | element 2 |
| 4 | 25.201 | d4 | air |  |
| 5 | infinity | 3 | 1.7725 / 49.6 | element 3 |
| 6 | -21.275 | 0.2 | air |  |
| 7 | 24.055 | 4.94 | 1.72916 / 54.68 | element 4 |
| 8 | -14.353 | 1.7 | 1.84666 / 23.78 | element 5 |
| 9 | -79.774 | d9 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22 | mm | 0.088 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 1 is the normal one, where the moving group magnifies by -1. In positions 2 and 3 it
  magnifies by -0.9 and -1.1.
- The patent prints 25.79 for the space to the image, and a shift of the image of +0.17 and +0.14 in
  positions 2 and 3.
- The table was read by an AI from the text of the patent and traced before it was taken.
