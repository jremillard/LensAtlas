# Television zoom lens with parallel light paths in the color prism, f = 13.8 to 39.4 mm

- lens: US4444472A/table-1
- source: US4444472A
- example: Table 1
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.813 to 39.356
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for color television cameras. Behind it stands the prism that splits the light
into three colors. All middle rays run parallel to the axis there, so the color filters act the same
over the whole picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d12 |
|---|---|---|---|---|
| 1 | 13.813 | 1.791 | 15.056 | 4.7604 |
| 2 | 23.329 | 10.462 | 9.92 | 1.2352 |
| 3 | 39.356 | 15.599 | 1.243 | 4.7604 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.69299 | 2 | 1.80518 / 25.4 |  |
| 2 | 36.80299 | 7.44 | 1.58913 / 61.1 |  |
| 3 | -90.86301 | 0.12 | air |  |
| 4 | 27.11501 | 4.4 | 1.58913 / 61.1 |  |
| 5 | 96.972 | d5 | air |  |
| 6 | -921.15894 | 0.9 | 1.62299 / 58.2 |  |
| 7 | 11.497 | 3.38 | air |  |
| 8 | -18.12801 | 0.9 | 1.51633 / 64.1 |  |
| 9 | 15.921 | 2.63 | 1.80518 / 25.4 |  |
| 10 | 76.146 | d10 | air |  |
| 11 | 34.963 | 2.56 | 1.58913 / 61.1 |  |
| 12 | -69.15401 | d12 | air |  |
| 13 | infinity | 7.5 | 1.51633 / 64.1 | glass plate |
| 14 | infinity | 2.5 | air |  |
| 15 | infinity | 4.71 | air | diaphragm, stop |
| 16 | -13.78925 | 1.2 | 1.72916 / 54.7 |  |
| 17 | 69.4698 | 2 | 1.7552 / 27.5 |  |
| 18 | -44.74146 | 9.2 | air |  |
| 19 | -148.54586 | 3.5 | 1.60311 / 60.7 |  |
| 20 | -23.68433 | 0.2 | air |  |
| 21 | 99.1543 | 1.2 | 1.84666 / 23.9 |  |
| 22 | 22.4088 | 5 | 1.617 / 62.3 |  |
| 23 | -51.37389 | 0.2 | air |  |
| 24 | 25.28543 | 3 | 1.56873 / 63.1 |  |
| 25 | 222.13584 | 2 | air |  |
| 26 | infinity | 32 | 1.6825 / 44.7 | color splitting prism |
| 27 | infinity | 1 | air |  |
| 28 | infinity | 8.25 | 1.51633 / 64.1 | filter |
| 29 | infinity | 4.600866 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.813 | mm | 0.0553 | printed | below the table |
| f_2 | focal length | position 2 | 23.329 | mm | 0.0933 | printed | below the table |
| f_3 | focal length | position 3 | 39.356 | mm | 0.157 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the diaphragm in front of the fixed rear group, which begins with a negative
  group. Surface 15 is the plane surface in air at this place, so it is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
