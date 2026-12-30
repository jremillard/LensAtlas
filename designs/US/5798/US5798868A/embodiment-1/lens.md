# Projection lens with a long space behind it, 142 mm, F/4.6, embodiment 1

- lens: US5798868A/embodiment-1
- source: US5798868A
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 141.51
- f_number: 4.6
- half_field_deg: 17.5
- wavelength_um: 0.5876
- reading: AI

## Description

A long projection lens for three liquid crystal panels, by LG Electronics. The space behind the lens
is almost twice as long as the focal length, so that mirrors and a prism fit in.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.5 | 5.3 | 1.48749/70.4 |  |
| 2 | 911.9 | 0.2 | air |  |
| 3 | 72 | 3.2 | 1.58913/61.3 |  |
| 4 | 38.54 | 5.5 | air |  |
| 5 | 150 | 3 | 1.58913/61.3 |  |
| 6 | 56.04 | 27 | air |  |
| 7 | infinity | 25 | air | stop |
| 8 | 82.5 | 8.2 | 1.62588/35.7 |  |
| 9 | -82.5 | 2.3 | 1.63854/55.5 |  |
| 10 | 117.1 | 50 | air |  |
| 11 | -115 | 2.8 | 1.69895/30.1 |  |
| 12 | 189 | 9 | 1.48749/70.4 |  |
| 13 | -83.4 | 0.2 | air |  |
| 14 | -265 | 6.2 | 1.48749/70.4 |  |
| 15 | -89.95 | 0.2 | air |  |
| 16 | 915 | 6 | 1.48749/70.4 |  |
| 17 | -138.3 | 255.28 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 141.51 | mm | 0.566 | printed | table |
| bf | paraxial image from the last surface |  | 255.28 | mm | 1.02 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent says that the distance behind the lens (fb) includes a block 37 mm thick with the index
  1.417. The printed distance follows from the table without the block, so it is the distance in
  air, and the block is left out here.
- Half field: W = 17.5 in the patent. The picture then reaches 45 mm from the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
