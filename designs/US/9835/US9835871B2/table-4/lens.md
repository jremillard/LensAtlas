# Binocular with image stabilization, angular magnification 12.006

- lens: US9835871B2/table-4
- source: US9835871B2
- example: Table 4, in text.md
- type: viewfinder
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A binocular with image stabilization by Nikon Vision from the patent "Anti-vibration optical
system": the eye looks through it and sees the scene 12.006 times as large as without it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter 41.86.
- Half field: 2.5 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.157 | 6.8 | 1.5168 / 64.12 |  |
| 2 | -283.382 | 0.5 | air |  |
| 3 | 71.496 | 6.5 | 1.49782 / 82.56 |  |
| 4 | -124.173 | 2.5 | 1.79952 / 42.26 |  |
| 5 | 140.217 | 31.6 | air |  |
| 6 | 56.292 | 3.2 | 1.51742 / 52.32 |  |
| 7 | -760.199 | 2.6 | air |  |
| 8 | infinity | 1.5 | 1.58913 / 61.18 |  |
| 9 | 30.965 | 14.7 | air |  |
| 10 | infinity | 40.7 | 1.56883 / 56.32 | plane plate |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 56.1 | 1.5168 / 64.12 | plane plate |
| 13 | infinity | 10.6 | air |  |
| 14 | infinity | 7.5 | air |  |
| 15 | -51.8 | 1.5 | 1.80518 / 25.43 |  |
| 16 | 33 | 5.5 | 1.713 / 53.89 |  |
| 17 | -28 | 0.2 | air |  |
| 18 | 50 | 6.2 | 1.713 / 53.89 |  |
| 19 | -18 | 1.2 | 1.80518 / 25.43 |  |
| 20 | -50 | 0.2 | air |  |
| 21 | 18.5 | 3.8 | 1.713 / 53.89 |  |
| 22 | 109.893 | 13.8 | air |  |
| 23 | infinity | 0 | air | stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective | focal length of the surfaces 1 to 9 alone | the whole objective | 180 | mm | 0.72 | printed | lens table in text.md |
| f_1 | focal length of the surfaces 1 to 5 alone | first group of the objective | 108 | mm | 0.432 | printed | lens table in text.md |
| f_2 | focal length of the surfaces 6 to 9 alone | second group of the objective | -123 | mm | 0.492 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal length of the objective (180 mm, surfaces 1 to 9), of its two groups,
  the F-number 4.3 and the angle of view of 5 degrees. The plane plates behind the objective are the
  erecting prisms, drawn straight. The second lens of the second group moves sideways to steady the
  picture.
- The last surface is the pupil of the eye, at the printed distance behind the eyepiece.
- Calculated, the light leaves with a convergence of 0.2 dioptres (1/m; negative: as from a picture
  in front of the eye) and the angular magnification is 12.006. One wrong radius would change that
  by much more, so it checks the whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
