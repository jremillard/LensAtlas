# Projection lens for liquid crystal panels, 35.1 mm, F/1.7, version 4

- lens: US6124978A/embodiment-4
- source: US6124978A
- example: Embodiment 4 (Table 4), in text.md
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

- Object at a distance of 774.8 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter 20.66.
- Half field: 16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.6959 | 8.00091 | 1.839319 / 36.9 |  |
| 2 | 60.1955 | 0.3 | air |  |
| 3 | 24.1386 | 5.66029 | 1.652217 / 33.5 |  |
| 4 | 12.394 | 10 | air |  |
| 5 | infinity | 6.31 | air | stop |
| 6 | -15.0654 | 3.92405 | 1.761666 / 27.3 |  |
| 7 | 73.557 | 9.00008 | 1.732333 / 54.4 |  |
| 8 | -22.9801 | 0.3 | air |  |
| 9 | 1526.3124 | 10.00356 | 1.776205 / 49.3 |  |
| 10 | -38.4678 | 0.3 | air |  |
| 11 | 39.1598 | 5.00754 | 1.808105 / 46.3 |  |
| 12 | 115.746 | 6.99534 | air |  |
| 13 | infinity | 32 | 1.624084 / 36.0 | prism that joins the colors |
| 14 | infinity | 0 | air |  |
| 15 | infinity | 0.7 | 1.460075 / 68.1 | front glass of the liquid crystal panel |
| 16 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image behind the last surface | object at the distance above | 0 | mm | 0.05 | printed | the table ends at the picture of the panel |
| ratio_1 | focal length of the whole lens divided by that of surfaces 1 to 4 |  | 0.18 |  | 0.01 | printed | Condition (3) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the focal length. It comes out 35.13 mm, and the printed ratios of focal
  lengths confirm it. The entrance pupil is this value divided by the printed F-number.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, which is the liquid crystal.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.2 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
