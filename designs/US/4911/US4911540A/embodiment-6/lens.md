# Zoom lens, 7 elements, 10 to 20 mm, f/2.7

- lens: US4911540A/embodiment-6
- source: US4911540A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 20
- f_number: 2.7
- half_field_deg: 22.9 to 11.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 7 elements with
spherical surfaces only. The focal length is 10 to 20 mm at f/2.7, with a half field of 22.9 to 11.9
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d8 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.7 | 22.9 | 0.6 | 0.8 | 11.155 | 0.1625526 |
| 2 | 14 | 2.7 | not given | 5.732 | 1.123 | 5.7 | 0.1621873 |
| 3 | 20 | 2.7 | 11.9 | 10.455 | 0.8 | 1.3 | 0.1625445 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.2347 | 3.2 | 1.6968 / 55.52 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | infinity | 0.9 | 1.6968 / 55.52 | element 2 |
| 4 | 10.2522 | 2.1 | air |  |
| 5 | -23.26 | 0.9 | 1.49216 / 57.5 | element 3 |
| 6 | 15.1177 | d6 | air |  |
| 7 | 12.8008 | 2.3 | 1.58362 / 30.37 | element 4 |
| 8 | infinity | d8 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 10.8749 | 2.4 | 1.7725 / 49.66 | element 5 |
| 11 | -21.2632 | 0.25 | air |  |
| 12 | -10.4033 | 3.9402 | 1.84666 / 23.78 | element 6 |
| 13 | 10.4033 | 0.3877 | air |  |
| 14 | 17.5504 | 2.5 | 1.85026 / 32.28 | element 7 |
| 15 | -9.8636 | 4 | air |  |
| 16 | infinity | 9.4 | 1.51633 / 64.15 | plane plate |
| 17 | infinity | 5.1 | 1.54771 / 62.83 | plane plate |
| 18 | infinity | 0.9 | air |  |
| 19 | infinity | 0.7 | 1.51633 / 64.15 | plane plate |
| 20 | infinity | 0.31 | air |  |
| 21 | infinity | 0.6 | 1.48749 / 70.2 | plane plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.04 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 20 | mm | 0.08 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: radius 11 is printed without a minus sign, as 21.2632. Only with -21.2632 do
  the three focal lengths follow and the image stays in place; element 5 is biconvex in the other
  embodiments.
- The plane plates behind the last lens are the parts in front of the sensor. The image lies 0.16 mm
  behind the last face.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.012 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
