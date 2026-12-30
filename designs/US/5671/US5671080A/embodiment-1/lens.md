# Camera lens for scanning with a mirror, 24 mm

- lens: US5671080A/embodiment-1
- source: US5671080A
- example: Embodiment 1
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
| 2 | 10.7547 | 2.35 | 1.77250 / 49.66 |  |
| 3 | -24.4181 | 0.08 | air |  |
| 4 | -18.3665 | 0.8 | 1.54072 / 47.20 |  |
| 5 | 9.1058 | 3.5431 | air |  |
| 6 | -20.2918 | 0.8 | 1.54814 / 45.78 |  |
| 7 | 14.1893 | 2.621 | air |  |
| 8 | 29.8342 | 2.35 | 1.69680 / 55.52 |  |
| 9 | -29.8342 | 0.15 | air |  |
| 10 | 31.5186 | 3.65 | 1.69680 / 55.52 |  |
| 11 | -11.6 | 1 | 1.69895 / 30.12 |  |
| 12 | -49.9851 | 2 | air |  |
| 13 | infinity | 0.77 | 1.54771 / 62.83 | filter or prism |
| 14 | infinity | 2.1 | 1.52420 / 70.20 | filter or prism |
| 15 | infinity | 1.86 | 1.54771 / 62.83 | filter or prism |
| 16 | infinity | 2 | 1.54771 / 62.83 | filter or prism |
| 17 | infinity | 8 | 1.51633 / 64.15 | filter or prism |
| 18 | infinity | 5 | air |  |
| 19 | infinity | 0.75 | 1.48749 / 70.20 | filter or prism |
| 20 | infinity | 1.398 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| D_f | air space behind surface 5 divided by the focal length |  | 0.1476 |  | 0.001 | printed | values for the conditions |
| fR_fF | focal length of the rear group (surfaces 6 to 12) divided by that of the front group (surfaces 2 to 5) |  | 0.6702 |  | 0.00268 | printed | header of the example |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: calculated from the table. The patent prints it only for examples 5 to 7, also 24
  mm; the printed value of D/f gives the same.
- F-number and field: printed only for examples 5 to 7, F/4 and an image height of 5.4 mm.
- The last thickness, from the cover glass to the image, is not printed. It was calculated for an
  object at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
