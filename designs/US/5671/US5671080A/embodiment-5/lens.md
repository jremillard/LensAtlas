# Camera lens for scanning with a mirror, 24 mm

- lens: US5671080A/embodiment-5
- source: US5671080A
- example: Embodiment 5
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24
- f_number: 4
- half_field_deg: 12.7
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a video camera that takes a still picture with many more points than its sensor has. A
mirror in front of the lens turns a little between the exposures, so that the sensor sees one part
of the picture after the other. The stop is therefore in front of the lens. Two lens groups with a
wide air space between them; filters and a prism stand in front of the sensor. By Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.3 | air | stop |
| 2 | 11.7378 | 2.6 | 1.78800 / 47.38 |  |
| 3 | -11.7378 | 0.8 | 1.53256 / 45.91 |  |
| 4 | 11.7378 | 3.5309 | air |  |
| 5 | -5.7656 | 0.8 | 1.83400 / 37.16 |  |
| 6 | 34.3011 | 0.3868 | air |  |
| 7 | 19.9609 | 4.6 | 1.60311 / 60.70 |  |
| 8 | -7.7218 | 0.15 | air |  |
| 9 | 66.9671 | 3 | 1.67003 / 47.25 |  |
| 10 | -11.0553 | 0.5 | air |  |
| 11 | -8.4014 | 0.9 | 1.83400 / 37.16 |  |
| 12 | -16.4782 | 2 | air |  |
| 13 | infinity | 4.63 | 1.54771 / 62.83 | filter or prism |
| 14 | infinity | 2.1 | 1.52420 / 70.20 | filter or prism |
| 15 | infinity | 8 | 1.51633 / 64.15 | filter or prism |
| 16 | infinity | 5 | air |  |
| 17 | infinity | 0.75 | 1.48749 / 70.20 | filter or prism |
| 18 | infinity | 1.398 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24 | mm | 0.096 | printed | header of the example |
| D_f | air space behind surface 4 divided by the focal length |  | 0.1471 |  | 0.001 | printed | values for the conditions |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Half field: calculated from the printed image height of 5.4 mm and the focal length.
- The last thickness, from the cover glass to the image, is not printed. It was calculated for an
  object at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
