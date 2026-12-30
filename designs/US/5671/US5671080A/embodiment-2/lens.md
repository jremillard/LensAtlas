# Camera lens for scanning with a mirror, 24 mm

- lens: US5671080A/embodiment-2
- source: US5671080A
- example: Embodiment 2
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24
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
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.3 | air | stop |
| 2 | 11.6527 | 2.6 | 1.78800 / 47.38 |  |
| 3 | -11.6527 | 0.8 | 1.53256 / 45.91 |  |
| 4 | 11.6527 | 3.5349 | air |  |
| 5 | -5.7149 | 0.8 | 1.83400 / 37.16 |  |
| 6 | 30.9492 | 0.302 | air |  |
| 7 | 19.7222 | 4.6 | 1.60311 / 60.70 |  |
| 8 | -7.6167 | 0.15 | air |  |
| 9 | 57.8307 | 3.1 | 1.67003 / 47.25 |  |
| 10 | -10.7252 | 0.42 | air |  |
| 11 | -8.5095 | 0.9 | 1.83400 / 37.16 |  |
| 12 | -17.5084 | 2 | air |  |
| 13 | infinity | 0.77 | 1.54771 / 62.83 | filter or prism |
| 14 | infinity | 2.1 | 1.52420 / 70.20 | filter or prism |
| 15 | infinity | 1.86 | 1.54771 / 62.83 | filter or prism |
| 16 | infinity | 2 | 1.54771 / 62.83 | filter or prism |
| 17 | infinity | 8 | 1.51633 / 64.15 | filter or prism |
| 18 | infinity | 5 | air |  |
| 19 | infinity | 0.75 | 1.48749 / 70.20 | filter or prism |
| 20 | infinity | 1.405 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| D_f | air space behind surface 4 divided by the focal length |  | 0.1473 |  | 0.001 | printed | values for the conditions |
| fR_fF | focal length of the rear group (surfaces 5 to 12) divided by that of the front group (surfaces 2 to 4) |  | 2.518 |  | 0.0101 | printed | header of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: calculated from the table. The patent prints it only for examples 5 to 7, also 24
  mm; the printed value of D/f gives the same.
- F-number and field: printed only for examples 5 to 7, F/4 and an image height of 5.4 mm.
- The last thickness, from the cover glass to the image, is not printed. It was calculated for an
  object at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
