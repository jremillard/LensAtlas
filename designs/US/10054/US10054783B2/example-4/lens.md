# Endoscope objective with a variable direction of view, 5 elements, 1 mm, f/3.73

- lens: US10054783B2/example-4
- source: US10054783B2
- example: Example 4, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.73
- half_field_deg: 44.3
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective with a variable direction of view by Olympus from the patent "Endoscope
objective optical system". It has 5 elements with spherical surfaces only. The focal length is 1 mm
at f/3.73, with a half field of 44.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 35.852 from surface 1.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.617835 | 0.1791428 | 1.806098 / 40.925996 |  |
| 2 | 0.819238 | 0.2025591 | air |  |
| 3 | infinity | 0.4477511 | 2.0033 / 28.27328 | prism or plane plate |
| 4 | infinity | 0.4477511 | 2.0033 / 28.27328 | prism or plane plate |
| 5 | infinity | 0.08955022 | air |  |
| 6 | infinity | 0.5820765 | 2.0033 / 28.27328 | prism or plane plate |
| 7 | infinity | 0.4477511 | 2.0033 / 28.27328 | prism or plane plate |
| 8 | infinity | 0.1074603 | air |  |
| 9 | infinity | 0.02686507 | air | stop |
| 10 | infinity | 0.5373013 | 2.0033 / 28.27328 | prism or plane plate |
| 11 | infinity | 0.5373013 | 2.0033 / 28.27328 | prism or plane plate |
| 12 | infinity | 0.1164153 | air |  |
| 13 | -13.4875 | 0.3582857 | 1.806098 / 40.881692 |  |
| 14 | -2.391508 | 0.02686507 | air |  |
| 15 | 2.447604 | 0.4477511 | 1.882997 / 40.765107 |  |
| 16 | 18.23645 | 0.2325315 | air |  |
| 17 | 2.986169 | 0.2238756 | 1.84666 / 23.77794 |  |
| 18 | 1.052876 | 0.6268516 | 1.496999 / 81.545888 |  |
| 19 | -5.667179 | 1.478543 | air |  |
| 20 | infinity | 0.3582857 | 1.51633 / 64.142022 | prism or plane plate |
| 21 | infinity | 0.3134258 | 1.6135 / 50.2 | plane plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text calls the printed angle of 88.6 degrees a half angle. The table shows that it must be the
  full angle: at half of it the picture is sharp (about 2 to 6 um), at the printed angle the light
  barely passes the prisms and the picture is blurred.
- The three blocks at the front are prisms that turn the direction of view. The surfaces 4, 7, 11
  are the reflecting ones. The light path is drawn straight, as in the table.
- The last surfaces are the cover glasses of the camera chip. The image lies on the back of the last
  glass, so the last thickness is glass and not air.
- The table was read by an AI from the text of the patent and traced before it was taken.
