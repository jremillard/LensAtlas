# Projection lens for liquid crystal panels, 35 mm, F/1.4, version 2

- lens: US6115194A/embodiment-2
- source: US6115194A
- example: Embodiment 2 (Table 2), in text.md
- type: projection lens
- elements: 9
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

- Object at a distance of 815.8 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter 25.02.
- Half field: 15.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.0893 | 9.1 | 1.808101 / 46.6 |  |
| 2 | -359.8826 | 7.8 | air |  |
| 3 | -101.6593 | 3 | 1.489151 / 70.2 |  |
| 4 | 20.0845 | 5.10009 | air |  |
| 5 | 520.5482 | 3 | 1.489151 / 70.2 |  |
| 6 | 23.3358 | 6 | 1.808101 / 46.6 |  |
| 7 | 615.5503 | 2.94 | air |  |
| 8 | infinity | 8.51 | air | stop |
| 9 | -22.7254 | 5 | 1.855065 / 23.8 |  |
| 10 | 98.5966 | 11.1 | 1.716150 / 53.9 |  |
| 11 | -27.8018 | 0.3 | air |  |
| 12 | 212.8412 | 7.18 | 1.808101 / 46.6 |  |
| 13 | -72.0148 | 0.3 | air |  |
| 14 | 44.6976 | 7.04 | 1.808101 / 46.6 |  |
| 15 | 179.5327 | 11.09 | air |  |
| 16 | infinity | 32 | 1.624089 / 36.3 | prism that joins the colors |
| 17 | infinity | 0 | air |  |
| 18 | infinity | 0.7 | 1.460076 / 67.8 | front glass of the liquid crystal panel |
| 19 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image behind the last surface | object at the distance above | 0 | mm | 0.05 | printed | the table ends at the picture of the panel |
| ratio_1 | focal length of the whole lens divided by that of surfaces 3 to 4 |  | -1.03 |  | 0.01 | printed | Condition (4) |
| ratio_2 | focal length of the whole lens divided by that of surfaces 12 to 15 |  | 1.01 |  | 0.01 | printed | Condition (1) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14: the patent prints the index 1.808161. The same glass has 1.808101 in all other places,
  so this is a misprint.
- The patent does not print the focal length. It comes out 35.03 mm, and the printed ratios of focal
  lengths confirm it. The entrance pupil is this value divided by the printed F-number.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, which is the liquid crystal.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.7 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
