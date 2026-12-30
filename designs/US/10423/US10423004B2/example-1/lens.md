# Telescope with image stabilizer, 12 x 32

- lens: US10423004B2/example-1
- source: US10423004B2
- example: Example 1, in text.md
- type: telescope
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

One half of a binocular by Nikon Vision that magnifies 12 times, with a front opening of 32 mm, from
the patent "Telescope optical system and optical apparatus". Two lens groups behind the front lens
tilt together to keep the picture still when the hand shakes. An eyepiece of four lenses shows the
picture to the eye.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 32.
- Half field: 2.5 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.8952 | 5 | 1.58913 / 61.25 |  |
| 2 | -52.4236 | 1.7 | 1.6398 / 34.57 |  |
| 3 | -344.505 | 9.200012 | air |  |
| 4 | 42.01402 | 5 | 1.62041 / 60.34 |  |
| 5 | 291.8954 | 15 | air |  |
| 6 | -5000 | 2.5 | 1.62041 / 60.34 |  |
| 7 | 32.21564 | 15 | air |  |
| 8 | infinity | 50 | 1.56883 / 56.04 | plane plate |
| 9 | infinity | 1.2 | air |  |
| 10 | infinity | 41 | 1.56883 / 56.04 | plane plate |
| 11 | infinity | 10 | air |  |
| 12 | -90 | 1.5 | 1.5168 / 64.20 |  |
| 13 | 36.45254 | 9.148863 | air |  |
| 14 | infinity | 8.312495 | air | image inside the telescope |
| 15 | -90 | 4 | 1.5168 / 64.20 |  |
| 16 | -20.3404 | 0.2 | air |  |
| 17 | 2496.21 | 1.5 | 1.84666 / 23.78 |  |
| 18 | 18.6 | 8 | 1.6968 / 55.46 |  |
| 19 | -31.9715 | 0.2 | air |  |
| 20 | 17.5 | 5 | 1.62041 / 60.34 |  |
| 21 | 176.9582 | 15.56361 | air |  |
| 22 | infinity | 0 | air | pupil of the eye |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 12 |  | 0.06 | printed | lens table in text.md |
| f_objective | focal length of the objective | surfaces 1 to 11, before the eyepiece | 160 | mm | 0.64 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The two thick glass blocks are the prisms that turn the picture upright; their path is drawn
  straight.
- The patent also prints where the surfaces of the two tilting groups move when the groups are
  turned by some degrees against hand shake. That state is not given here.
- The stop is the first lens surface, as the text says; its light bundle of 32 mm leaves through the
  pupil of the eye.
- Calculated, the light leaves with a convergence of 0.01 dioptres (1/m; negative: as from a picture
  in front of the eye) and the angular magnification is 12.018. One wrong radius would change that
  by much more, so it checks the whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
