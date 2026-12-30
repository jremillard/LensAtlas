# Endoscope objective with a variable direction of view, 5 elements, 1.584 mm, f/4.479

- lens: US10054783B2/example-7
- source: US10054783B2
- example: Example 7, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.584
- f_number: 4.479
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective with a variable direction of view by Olympus from the patent "Endoscope
objective optical system". It has 5 elements with spherical surfaces only. The focal length is 1.584
mm at f/4.479, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 40.00947 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.932838 | 0.2000473 | 1.806098 / 40.925996 |  |
| 2 | 0.9752386 | 0.2364146 | air |  |
| 3 | infinity | 0.5 | 2.0033 / 28.273280 | prism or plane plate |
| 4 | infinity | 0.5 | 2.0033 / 28.273280 | prism or plane plate |
| 5 | infinity | 0.1 | air |  |
| 6 | infinity | 0.65 | 2.0033 / 28.273280 | prism or plane plate |
| 7 | infinity | 0.5 | 2.0033 / 28.273280 | prism or plane plate |
| 8 | infinity | 0.12 | air |  |
| 9 | infinity | 0.03 | air | stop |
| 10 | infinity | 0.600142 | 2.0033 / 28.273280 | prism or plane plate |
| 11 | infinity | 0.600142 | 2.0033 / 28.273280 | prism or plane plate |
| 12 | infinity | 0.13 | air |  |
| 13 | -4.357899 | 0.4000947 | 1.806098 / 40.881692 |  |
| 14 | -2.450486 | 0.03 | air |  |
| 15 | 3.676665 | 0.5 | 1.882997 / 40.765107 |  |
| 16 | -9.095195 | 0.3749307 | air |  |
| 17 | 3.451026 | 0.25 | 1.84666 / 23.777940 |  |
| 18 | 1.273489 | 0.7 | 1.496999 / 81.545888 |  |
| 19 | infinity | 0.03 | air |  |
| 20 | infinity | 0.3 | 1.51633 / 64.142022 | prism or plane plate |
| 21 | infinity | 1.840969 | air |  |
| 22 | infinity | 0.4000947 | 1.51633 / 64.142022 | prism or plane plate |
| 23 | infinity | 0.35 | 1.6135 / 50.200000 | plane plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.584 | mm | 0.00634 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text calls the printed angle of 60 degrees a half angle. The table shows that it must be the
  full angle: at half of it the picture is sharp (about 2 to 6 um), at the printed angle the light
  barely passes the prisms and the picture is blurred.
- The three blocks at the front are prisms that turn the direction of view. The surfaces 4, 7, 11
  are the reflecting ones. The light path is drawn straight, as in the table.
- The last surfaces are the cover glasses of the camera chip. The image lies on the back of the last
  glass, so the last thickness is glass and not air.
- The endoscope also has a dome of sapphire in front of the lens (outer diameter 5.4 mm, outer
  radius 2.7 mm, 0.3 mm thick). It is not part of the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
