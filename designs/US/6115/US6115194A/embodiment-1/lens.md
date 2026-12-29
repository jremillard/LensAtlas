# Projection lens for liquid crystal panels, 35 mm, F/1.4

- lens: US6115194A/embodiment-1
- source: US6115194A
- example: Embodiment 1 (Table 1), in text.md
- type: projection lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 1.4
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

- Object at a distance of 798.8 from surface 1.
- Stop: surface 10.
- Entrance pupil diameter 25.01.
- Half field: 15.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.0824 | 7.7 | 1.704445 / 30.1 |  |
| 2 | -346.2385 | 0.3 | air |  |
| 3 | 37.5533 | 6.42 | 1.855065 / 23.8 |  |
| 4 | 86.9737 | 4.92 | air |  |
| 5 | -629.5946 | 3 | 1.855065 / 23.8 |  |
| 6 | 18.5532 | 7.51 | air |  |
| 7 | -49.8672 | 4 | 1.489151 / 70.2 |  |
| 8 | 74.8754 | 6 | 1.808101 / 46.6 |  |
| 9 | -49.4312 | -4.36 | air |  |
| 10 | infinity | 16.36 | air | stop |
| 11 | -28.456 | 3 | 1.855065 / 23.8 |  |
| 12 | 228.928 | 12.04 | 1.776205 / 49.6 |  |
| 13 | -27.7681 | 0.3 | air |  |
| 14 | 125.2737 | 5.44 | 1.808101 / 46.6 |  |
| 15 | -153.7593 | 0.3 | air |  |
| 16 | 46.4771 | 5.72 | 1.808101 / 46.6 |  |
| 17 | 150.9219 | 11.26 | air |  |
| 18 | infinity | 32 | 1.624089 / 36.3 | prism that joins the colors |
| 19 | infinity | 0 | air |  |
| 20 | infinity | 0.7 | 1.460076 / 67.8 | front glass of the liquid crystal panel |
| 21 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image behind the last surface | object at the distance above | 0 | mm | 0.05 | printed | the table ends at the picture of the panel |
| ratio_1 | focal length of the whole lens divided by that of surfaces 5 to 6 |  | -1.66 |  | 0.01 | printed | Condition (4) |
| ratio_2 | focal length of the whole lens divided by that of surfaces 14 to 17 |  | 0.83 |  | 0.01 | printed | Condition (1) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance before the stop is negative, as printed: the plane of the stop lies inside the lens
  in front of it.
- The patent does not print the focal length. It comes out 35.01 mm, and the printed ratios of focal
  lengths confirm it. The entrance pupil is this value divided by the printed F-number.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, which is the liquid crystal. With it the outermost ray crosses the axis 0.05 mm
  too early, as in the drawing of the spherical aberration (Fig. 3 of the patent).
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.8 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
