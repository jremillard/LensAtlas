# Telescope with image stabilizer, 12 x 32

- lens: US10423004B2/example-2
- source: US10423004B2
- example: Example 2, in text.md
- type: telescope
- elements: 11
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
| 1 | 117.7685 | 5 | 1.58913 / 61.25 |  |
| 2 | -54.8811 | 1.7 | 1.6398 / 34.57 |  |
| 3 | -409.448 | 3.20003 | air |  |
| 4 | 45.11286 | 1 | 1.64769 / 33.84 |  |
| 5 | 30.2561 | 5 | 1.67 / 57.35 |  |
| 6 | 226.0765 | 15 | air |  |
| 7 | 334.1271 | 2 | 1.64769 / 33.84 |  |
| 8 | -52.278 | 1 | 1.67 / 57.35 |  |
| 9 | 32.58083 | 18 | air |  |
| 10 | infinity | 50 | 1.56883 / 56.04 | plane plate |
| 11 | infinity | 1.2 | air |  |
| 12 | infinity | 41 | 1.56883 / 56.04 | plane plate |
| 13 | infinity | 10 | air |  |
| 14 | -90 | 1.5 | 1.5168 / 64.20 |  |
| 15 | 36.45254 | 7.958721 | air |  |
| 16 | infinity | 8.11424 | air | image inside the telescope |
| 17 | -90 | 4 | 1.5168 / 64.20 |  |
| 18 | -19.63 | 0.2 | air |  |
| 19 | 3147.821 | 1.5 | 1.84666 / 23.78 |  |
| 20 | 18.64506 | 8 | 1.6968 / 55.46 |  |
| 21 | -32.7346 | 0.2 | air |  |
| 22 | 17.5 | 5 | 1.62041 / 60.34 |  |
| 23 | 237.0839 | 15.12728 | air |  |
| 24 | infinity | 0 | air | pupil of the eye |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 12 |  | 0.06 | printed | lens table in text.md |
| f_objective | focal length of the objective | surfaces 1 to 13, before the eyepiece | 159.9954 | mm | 0.64 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The two thick glass blocks are the prisms that turn the picture upright; their path is drawn
  straight.
- The patent also prints where the surfaces of the two tilting groups move when the groups are
  turned by some degrees against hand shake. That state is not given here.
- The stop is the first lens surface, as the text says; its light bundle of 32 mm leaves through the
  pupil of the eye.
- Calculated, the light leaves with a convergence of 0 dioptres (1/m; negative: as from a picture in
  front of the eye) and the angular magnification is 11.923. One wrong radius would change that by
  much more, so it checks the whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
