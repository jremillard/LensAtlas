# Binocular with image stabilization, angular magnification 6.003

- lens: US9835871B2/table-2
- source: US9835871B2
- example: Table 2, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 3.75
- wavelength_um: 0.5876
- reading: AI

## Description

A binocular with image stabilization by Nikon Vision from the patent "Anti-vibration optical
system": the eye looks through it and sees the scene 6.003 times as large as without it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter 20.87.
- Half field: 3.75 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.5 | 5 | 1.58913 / 61.18 |  |
| 2 | -36.5 | 1.5 | 1.71736 / 29.52 |  |
| 3 | -490 | 9.6 | air |  |
| 4 | 26.2 | 3 | 1.58144 / 40.75 |  |
| 5 | 560 | 3.9 | air |  |
| 6 | infinity | 1 | 1.58913 / 61.18 |  |
| 7 | 17 | 14.8 | air |  |
| 8 | infinity | 20 | 1.5168 / 64.12 | plane plate |
| 9 | infinity | 0.4 | air |  |
| 10 | infinity | 33.9 | 1.5168 / 64.12 | plane plate |
| 11 | infinity | 6.9 | air |  |
| 12 | infinity | 10 | air |  |
| 13 | infinity | 1.2 | 1.80518 / 25.43 |  |
| 14 | 17.81 | 7.6 | 1.62041 / 60.29 |  |
| 15 | -17.81 | 0.2 | air |  |
| 16 | 17.81 | 4.1 | 1.62041 / 60.29 |  |
| 17 | infinity | 18.5 | air |  |
| 18 | infinity | 0 | air | stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective | focal length of the surfaces 1 to 7 alone | the whole objective | 96 | mm | 0.384 | printed | lens table in text.md |
| f_1 | focal length of the surfaces 1 to 3 alone | first group of the objective | 70.5 | mm | 0.282 | printed | lens table in text.md |
| f_2 | focal length of the surfaces 4 to 7 alone | second group of the objective | -115.3 | mm | 0.461 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal length of the objective (96 mm, surfaces 1 to 7), of its two groups,
  the F-number 4.6 and the angle of view of 7.5 degrees. The plane plates behind the objective are
  the erecting prisms, drawn straight. The second lens of the second group moves sideways to steady
  the picture.
- The last surface is the pupil of the eye, at the printed distance behind the eyepiece.
- Calculated, the light leaves with a convergence of 0.1 dioptres (1/m; negative: as from a picture
  in front of the eye) and the angular magnification is 6.003. One wrong radius would change that by
  much more, so it checks the whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
