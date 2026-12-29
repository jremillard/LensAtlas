# Projection lens for liquid crystal panels, 35.2 mm, F/1.7, version 2

- lens: US6124978A/embodiment-2
- source: US6124978A
- example: Embodiment 2 (Table 2), in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 1.7
- wavelength_um: 0.5461
- reading: AI

## Description

A bright lens for a projector with liquid crystal panels, by Fuji. The light meets the panel almost
at right angles over the whole field (telecentric), and the corners are nearly as bright as the
middle. Behind the lens stands a thick prism that joins the three colors. The table runs from the
screen to the panel.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.

## System

- Object at a distance of 693.9 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter 20.69.
- Half field: 15.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.8656 | 7.57 | 1.839615 / 42.8 |  |
| 2 | 83.5318 | 0.93 | air |  |
| 3 | 27.1074 | 6 | 1.489140 / 70.2 |  |
| 4 | 12.8483 | 10 | air |  |
| 5 | infinity | 6.39 | air | stop |
| 6 | -15.2177 | 4.44 | 1.855042 / 23.6 |  |
| 7 | 80.01 | 9.01 | 1.776206 / 49.4 |  |
| 8 | -23.9848 | 0.3 | air |  |
| 9 | -1512.9132 | 6.84 | 1.839615 / 42.8 |  |
| 10 | -37.2477 | 0.3 | air |  |
| 11 | 43.3879 | 5.1 | 1.839615 / 42.8 |  |
| 12 | 150.9418 | 7 | air |  |
| 13 | infinity | 32 | 1.624084 / 36.0 | prism that joins the colors |
| 14 | infinity | 0 | air |  |
| 15 | infinity | 0.7 | 1.460075 / 68.1 | front glass of the liquid crystal panel |
| 16 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image behind the last surface | object at the distance above | 0 | mm | 0.05 | printed | the table ends at the picture of the panel |
| ratio_1 | focal length of the whole lens divided by that of surfaces 1 to 4 |  | 0.25 |  | 0.01 | printed | Condition (3) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the focal length. It comes out 35.18 mm, and the printed ratios of focal
  lengths confirm it. The entrance pupil is this value divided by the printed F-number.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, which is the liquid crystal.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.5 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
