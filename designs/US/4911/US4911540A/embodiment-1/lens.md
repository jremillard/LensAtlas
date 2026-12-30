# Zoom lens, 8 elements, 10 to 25 mm, f/2.7

- lens: US4911540A/embodiment-1
- source: US4911540A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 25
- f_number: 2.7
- half_field_deg: 22.9 to 9.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements with
spherical surfaces only. The focal length is 10 to 25 mm at f/2.7, with a half field of 22.9 to 9.5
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

| position | focal length | F-number | half field (deg) | d2 | d6 | d8 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 2.7 | 22.9 | 0.6 | 0.8 | 16.845 | 0.1320574 |
| 2 | 16 | 2.7 | not given | 9.009 | 1.648 | 7.588 | 0.1319617 |
| 3 | 25 | 2.7 | 9.5 | 16.145 | 0.8 | 1.3 | 0.1320668 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.4963 | 3.1 | 1.6968 / 55.52 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 90.9077 | 0.9 | 1.6968 / 55.52 | element 2 |
| 4 | 12.225 | 2.1 | air |  |
| 5 | -25.9153 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 34.6067 | d6 | air |  |
| 7 | 25.4759 | 1.8 | 1.84666 / 23.78 | element 4 |
| 8 | infinity | d8 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 12.1366 | 5 | 1.7725 / 49.66 | element 5 |
| 11 | -17.8647 | 0.25 | air |  |
| 12 | -11.8425 | 1 | 1.78472 / 25.68 | element 6 |
| 13 | 11.8425 | 3.8357 | air |  |
| 14 | 75.7918 | 3.2 | 1.7859 / 44.18 | element 7 |
| 15 | -14.5977 | 0.15 | air |  |
| 16 | 53.2554 | 2.2 | 1.7859 / 44.18 | element 8 |
| 17 | -72.7609 | 4.6 | air |  |
| 18 | infinity | 9.4 | 1.51633 / 64.15 | plane plate |
| 19 | infinity | 5.1 | 1.54771 / 62.83 | plane plate |
| 20 | infinity | 0.9 | air |  |
| 21 | infinity | 0.7 | 1.51633 / 64.15 | plane plate |
| 22 | infinity | 0.31 | air |  |
| 23 | infinity | 0.6 | 1.48749 / 70.2 | plane plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.169 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.271 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 25 | mm | 0.423 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: space 8 at the shortest focal length is printed as 26.845 and taken as 16.845.
  The three spaces then add up to 18.245 at all positions, the focal length is 10.00 mm (8.16 as
  printed) and the image stays in place.
- The plane plates behind the last lens are the parts in front of the sensor. The image lies 0.13 mm
  behind the last face.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0055 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
