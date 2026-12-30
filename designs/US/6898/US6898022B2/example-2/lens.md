# Camera lens, 6 elements, 22.239 to 27.222 mm, f/5

- lens: US6898022B2/example-2
- source: US6898022B2
- example: Example 2 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.239 to 27.222
- f_number: 5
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
- Field: image heights up to 3.1.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d3 | d6 | d11 |
|---|---|---|---|---|
| 1 | 24.92 | 3.99 | 6.05 | 22.65063 |
| 2 | 22.239 | 2.41 | 7.63 | 22.56587 |
| 3 | 27.222 | 5.28 | 4.76 | 22.58142 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.94 | air | stop |
| 2 | 23.118 | 2.6 | 1.48749 / 70.23 | element 1 |
| 3 | -55.761 | d3 | air |  |
| 4 | -11.096 | 2.3 | 1.80518 / 25.42 | element 2 |
| 5 | -6.486 | 1.3 | 1.60342 / 38.03 | element 3 |
| 6 | 21.275 | d6 | air |  |
| 7 | infinity | 3.2 | 1.834 / 37.16 | element 4 |
| 8 | -21.479 | 0.3 | air |  |
| 9 | 19.23 | 4.5 | 1.7725 / 49.6 | element 5 |
| 10 | -13.947 | 1.8 | 1.80518 / 25.42 | element 6 |
| 11 | 44.846 | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.92 | mm | 0.0997 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 1 is the normal one, where the moving group magnifies by -1. In positions 2 and 3 it
  magnifies by -0.9 and -1.1.
- The patent prints 22.65 for the space to the image, and a shift of the image of -0.08 and -0.07 in
  positions 2 and 3.
- The table was read by an AI from the text of the patent and traced before it was taken.
