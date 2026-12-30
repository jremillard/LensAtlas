# Endoscope objective with a variable direction of view, 5 elements, 1.99 mm, f/4.55

- lens: US10054783B2/example-5
- source: US10054783B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.99
- f_number: 4.55
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective with a variable direction of view by Olympus from the patent "Endoscope
objective optical system". It has 5 elements with spherical surfaces only. The focal length is 1.99
mm at f/4.55, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 70 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.825 | 1.882997 / 40.765 | prism or plane plate |
| 2 | infinity | 0.825 | 1.882997 / 40.765 | prism or plane plate |
| 3 | infinity | 0.1 | air |  |
| 4 | infinity | 0.55 | 1.882997 / 40.76 | prism or plane plate |
| 5 | infinity | 0.55 | 1.882997 / 40.765 | prism or plane plate |
| 6 | infinity | 0.1 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | infinity | 0.55 | 1.882997 / 40.765 | prism or plane plate |
| 9 | infinity | 0.55 | 1.882997 / 40.765 | prism or plane plate |
| 10 | infinity | 0.23 | air |  |
| 11 | -1.295 | 0.25 | 1.518229 / 58.902 |  |
| 12 | infinity | 0.55 | 1.882997 / 40.765 |  |
| 13 | -1.953 | 0.03 | air |  |
| 14 | 7.916 | 0.5 | 1.882997 / 40.765 |  |
| 15 | -6.283 | 0.03 | air |  |
| 16 | 2.316 | 0.7 | 1.693495 / 50.811 |  |
| 17 | -5.137 | 0.25 | 1.95906 / 17.471 |  |
| 18 | 3.222 | 0.658 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.142 | prism or plane plate |
| 20 | infinity | 0.7 | 1.617722 / 49.832 | plane plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.99 | mm | 0.00796 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text calls the printed angle of 60 degrees a half angle. The table shows that it must be the
  full angle: at half of it the picture is sharp (about 2 to 6 um), at the printed angle the light
  barely passes the prisms and the picture is blurred.
- The three blocks at the front are prisms that turn the direction of view. The surfaces 2, 5, 9 are
  the reflecting ones. The light path is drawn straight, as in the table.
- The last surfaces are the cover glasses of the camera chip. The image lies on the back of the last
  glass, so the last thickness is glass and not air.
- The endoscope also has a dome of sapphire in front of the lens (outer diameter 5.4 mm, outer
  radius 2.7 mm, 0.17 mm thick; 0.6 mm in Example 6, which has the same lens). It is not part of the
  table.
- The table was read by an AI from the text of the patent and traced before it was taken.
