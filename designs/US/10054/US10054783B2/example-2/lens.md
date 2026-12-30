# Endoscope objective with a variable direction of view, 5 elements, 1 mm, f/4.48

- lens: US10054783B2/example-2
- source: US10054783B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 4.48
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective with a variable direction of view by Olympus from the patent "Endoscope
objective optical system". It has 5 elements with spherical surfaces only. The focal length is 1 mm
at f/4.48, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 25.253 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.852 | 0.126 | 1.806098 / 40.926 |  |
| 2 | 0.616 | 0.149 | air |  |
| 3 | infinity | 0.316 | 2.0033 / 28.273 | prism or plane plate |
| 4 | infinity | 0.316 | 2.0033 / 28.273 | prism or plane plate |
| 5 | infinity | 0.063 | air |  |
| 6 | infinity | 0.41 | 2.0033 / 28.273 | prism or plane plate |
| 7 | infinity | 0.316 | 2.0033 / 28.273 | prism or plane plate |
| 8 | infinity | 0.076 | air |  |
| 9 | infinity | 0.019 | air | stop |
| 10 | infinity | 0.379 | 2.0033 / 28.273 | prism or plane plate |
| 11 | infinity | 0.379 | 2.0033 / 28.273 | prism or plane plate |
| 12 | infinity | 0.082 | air |  |
| 13 | -2.751 | 0.253 | 1.806098 / 40.882 |  |
| 14 | -1.547 | 0.019 | air |  |
| 15 | 2.321 | 0.316 | 1.882997 / 40.765 |  |
| 16 | -5.742 | 0.237 | air |  |
| 17 | 2.179 | 0.158 | 1.84666 / 23.778 |  |
| 18 | 0.804 | 0.442 | 1.496999 / 81.546 |  |
| 19 | infinity | 1.313 | air |  |
| 20 | infinity | 0.253 | 1.51633 / 64.142 | prism or plane plate |
| 21 | infinity | 0.221 | 1.6135 / 50.200 | plane plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | lens table in text.md |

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
- The table was read by an AI from the text of the patent and traced before it was taken.
