# Projection lens for liquid crystal panels, 35.1 mm, F/1.7, version 3

- lens: US6124978A/embodiment-3
- source: US6124978A
- example: Embodiment 3 (Table 3), in text.md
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

- Object at a distance of 784.5 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter 20.65.
- Half field: 16.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.8309 | 5.65 | 1.608907 / 43.4 |  |
| 2 | 66.9112 | 0.3 | air |  |
| 3 | 21.8427 | 3.5 | 1.584810 / 40.6 |  |
| 4 | 13.1139 | 6.27 | air |  |
| 5 | infinity | 8.98 | air | stop |
| 6 | -12.761 | 5 | 1.855042 / 23.6 |  |
| 7 | 182.8704 | 9 | 1.808311 / 46.3 |  |
| 8 | -23.1413 | 0.3 | air |  |
| 9 | 1064.6856 | 9.6 | 1.839615 / 42.8 |  |
| 10 | -45.2881 | 0.3 | air |  |
| 11 | 46.4007 | 6 | 1.839615 / 42.8 |  |
| 12 | 270.1556 | 7 | air |  |
| 13 | infinity | 32 | 1.624084 / 36.0 | prism that joins the colors |
| 14 | infinity | 0 | air |  |
| 15 | infinity | 0.7 | 1.460075 / 68.1 | front glass of the liquid crystal panel |
| 16 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image behind the last surface | object at the distance above | 0 | mm | 0.05 | printed | the table ends at the picture of the panel |
| ratio_1 | focal length of the whole lens divided by that of surfaces 1 to 4 |  | 0.4 |  | 0.01 | printed | Condition (3) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the focal length. It comes out 35.10 mm, and the printed ratios of focal
  lengths confirm it. The entrance pupil is this value divided by the printed F-number.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, which is the liquid crystal.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.2 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
