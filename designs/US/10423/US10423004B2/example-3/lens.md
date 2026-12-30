# Telescope with image stabilizer, 12 x 42

- lens: US10423004B2/example-3
- source: US10423004B2
- example: Example 3, in text.md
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

One half of a binocular by Nikon Vision that magnifies 12 times, with a front opening of 42 mm, from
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
- Entrance pupil diameter 42.
- Half field: 2.5 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.3414 | 6.5 | 1.58913 / 61.25 |  |
| 2 | -94.7215 | 2 | 1.6398 / 34.57 |  |
| 3 | -2680 | 24.33875 | air |  |
| 4 | 47.69163 | 2 | 1.66755 / 41.93 |  |
| 5 | 29.61308 | 7 | 1.618 / 63.34 |  |
| 6 | 289.2566 | 18.02091 | air |  |
| 7 | -2184.3 | 3 | 1.62004 / 36.30 |  |
| 8 | -87.1396 | 1.5 | 1.618 / 63.34 |  |
| 9 | 35.7976 | 7.6517 | air |  |
| 10 | infinity | 50 | 1.56883 / 56.04 | plane plate |
| 11 | infinity | 1.2 | air |  |
| 12 | infinity | 41 | 1.56883 / 56.04 | plane plate |
| 13 | infinity | 10 | air |  |
| 14 | -90 | 1.5 | 1.5168 / 64.20 |  |
| 15 | 41.78046 | 8.99949 | air |  |
| 16 | infinity | 9.087886 | air | image inside the telescope |
| 17 | -90 | 6 | 1.5168 / 64.20 |  |
| 18 | -20.0545 | 0.2 | air |  |
| 19 | 369.963 | 1.5 | 1.84666 / 23.78 |  |
| 20 | 20.49168 | 8 | 1.6968 / 55.46 |  |
| 21 | -44.9397 | 0.2 | air |  |
| 22 | 18.93301 | 5 | 1.62041 / 60.34 |  |
| 23 | 150 | 17.46637 | air |  |
| 24 | infinity | 0 | air | pupil of the eye |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 12 |  | 0.06 | printed | lens table in text.md |
| f_objective | focal length of the objective | surfaces 1 to 13, before the eyepiece | 180 | mm | 0.72 | printed | lens table in text.md |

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
  front of the eye) and the angular magnification is 12.021. One wrong radius would change that by
  much more, so it checks the whole table.
- The table was read by an AI from the text of the patent and traced before it was taken.
