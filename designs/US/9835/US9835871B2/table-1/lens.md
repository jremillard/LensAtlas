# Binocular with image stabilization, angular magnification 7.021

- lens: US9835871B2/table-1
- source: US9835871B2
- example: Table 1, in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 3.2
- wavelength_um: 0.5876
- reading: AI

## Description

A binocular with image stabilization by Nikon Vision from the patent "Anti-vibration optical
system": the eye looks through it and sees the scene 7.021 times as large as without it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter 21.15.
- Half field: 3.2 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.405 | 4.5 | 1.5168 / 64.12 |  |
| 2 | -51.104 | 1.5 | 1.71736 / 29.52 |  |
| 3 | infinity | 0.5 | air |  |
| 4 | 56.199 | 3 | 1.5168 / 64.12 |  |
| 5 | 252.11 | 13.2 | air |  |
| 6 | 37.342 | 2.2 | 1.62004 / 36.24 |  |
| 7 | 352.381 | 2.7 | air |  |
| 8 | -527.009 | 1 | 1.56384 / 60.69 |  |
| 9 | 18.595 | 14.6 | air |  |
| 10 | infinity | 20 | 1.5168 / 64.12 | plane plate |
| 11 | infinity | 0.4 | air |  |
| 12 | infinity | 33.9 | 1.5168 / 64.12 | plane plate |
| 13 | infinity | 11.8 | air |  |
| 14 | infinity | 10 | air |  |
| 15 | -215 | 1.5 | 1.78472 / 25.68 |  |
| 16 | 18 | 6.5 | 1.62041 / 60.29 |  |
| 17 | -18 | 0.2 | air |  |
| 18 | 18 | 4 | 1.62041 / 60.29 |  |
| 19 | -140.808 | 17.3 | air |  |
| 20 | infinity | 0 | air | stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective | focal length of the surfaces 1 to 9 alone | the whole objective | 110 | mm | 0.44 | printed | lens table in text.md |
| f_1 | focal length of the surfaces 1 to 5 alone | first group of the objective | 60.5 | mm | 0.242 | printed | lens table in text.md |
| f_2 | focal length of the surfaces 6 to 9 alone | second group of the objective | -70 | mm | 0.28 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal length of the objective (110 mm, surfaces 1 to 9), of its two groups,
  the F-number 5.2 and the angle of view of 6.4 degrees. The plane plates behind the objective are
  the erecting prisms, drawn straight. The second lens of the second group moves sideways to steady
  the picture.
- The last surface is the pupil of the eye, at the printed distance behind the eyepiece.
- Calculated, the light leaves with a convergence of 1.8 dioptres (1/m; negative: as from a picture
  in front of the eye) and the angular magnification is 7.021. One wrong radius would change that by
  much more, so it checks the whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
