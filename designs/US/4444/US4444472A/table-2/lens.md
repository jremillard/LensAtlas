# Television zoom lens with parallel light paths in the color prism, f = 13.9 to 39.7 mm

- lens: US4444472A/table-2
- source: US4444472A
- example: Table 2, FIG. 6
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.937 to 39.716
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
- Stop: surface 13.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d5 | d10 | d12 |
|---|---|---|---|---|
| 1 | 13.937 | 1.791 | 15.056 | 10.9252 |
| 2 | 23.856 | 10.697 | 9.92 | 7.4 |
| 3 | 39.716 | 15.599 | 1.249 | 10.9252 |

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
| 9 | 15.291 | 2.63 | 1.80518 / 25.4 |  |
| 10 | 76.146 | d10 | air |  |
| 11 | 34.963 | 2.56 | 1.58913 / 61.1 |  |
| 12 | -69.15401 | d12 | air |  |
| 13 | infinity | 4.44 | air |  |
| 14 | -14.997 | 0 | 1.485 / 65.5 | layer without thickness |
| 15 | -14.997 | 1.2 | 1.72916 / 54.7 |  |
| 16 | 49.105 | 2 | 1.7552 / 27.5 |  |
| 17 | -63.243 | 9.2 | air |  |
| 18 | -163.48 | 3.5 | 1.60311 / 60.7 |  |
| 19 | -23.866 | 0.2 | air |  |
| 20 | 88.85699 | 1.2 | 1.84666 / 23.9 |  |
| 21 | 21.63 | 5.7 | 1.617 / 62.8 |  |
| 22 | -52.828 | 0.2 | air |  |
| 23 | 24.095 | 3 | 1.56873 / 63.1 |  |
| 24 | 160.73 | 2 | air |  |
| 25 | infinity | 32 | 1.69471 / 43.1 | color splitting prism |
| 26 | infinity | 1 | air |  |
| 27 | infinity | 6.6 | 1.51633 / 64.1 | filter |
| 28 | infinity | 5.67 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.937 | mm | 0.0557 | printed | below the table |
| f_2 | focal length | position 2 | 23.856 | mm | 0.0954 | printed | below the table |
| f_3 | focal length | position 3 | 39.716 | mm | 0.159 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 20 is printed as -88.85699. With the plus sign all three focal lengths fit
  to four digits, so it is used. With the minus sign they are 2.3 times too long.
- The indexes of the first two groups are printed with one digit less than in Table 1 and the radius
  of surface 9 as 15.291 instead of 15.921. With exactly these numbers the printed focal lengths
  follow.
- Stop: the text puts the diaphragm in front of the fixed rear group, which begins with a negative
  group. Surface 13 is the plane surface in air at this place, as in Table 1, so it is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
