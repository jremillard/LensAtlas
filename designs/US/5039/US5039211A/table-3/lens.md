# Zoom lens, 12 elements, 100 to 300 mm, f/5.6

- lens: US5039211A/table-3
- source: US5039211A
- example: Tables 3 and 4 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 100 to 300
- f_number: 5.6
- half_field_deg: 12.4 to 4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens capable of image blur
compensation". It has 12 elements with spherical surfaces only. The focal length is 100 to 300 mm at
f/5.6, with a half field of 12.4 to 4 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 5.6 | 12.4 | 7.709 | 44.64 | 7.309 | 62.47967 |
| 2 | 150 | not given | not given | 33.679 | 34.158 | 4.321 | 62.47845 |
| 3 | 200 | not given | not given | 46.594 | 23.707 | 4.777 | 62.47969 |
| 4 | 250 | not given | not given | 54.307 | 13.316 | 7.474 | 62.47863 |
| 5 | 300 | 5.6 | 4 | 59.428 | 2.999 | 11.691 | 62.47964 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 292.345 | 4.8 | 1.48749 / 70.2 | element 1 |
| 2 | -544.997 | 0.1 | air |  |
| 3 | 81.679 | 2.4 | 1.80518 / 25.4 | element 2 |
| 4 | 57.977 | 8.2 | 1.48749 / 70.2 | element 3 |
| 5 | -2918.895 | d5 | air |  |
| 6 | infinity | 4 | 1.80518 / 25.4 | element 4 |
| 7 | -46.049 | 1.6 | 1.6968 / 55.5 | element 5 |
| 8 | 57.256 | 4 | air |  |
| 9 | -49.454 | 1.8 | 1.72916 / 54.7 | element 6 |
| 10 | -3111.125 | d10 | air |  |
| 11 | 94.417 | 5.7 | 1.51633 / 64.1 | element 7 |
| 12 | -34.902 | 2 | 1.80518 / 25.4 | element 8 |
| 13 | -65.341 | d13 | air |  |
| 14 | 40.247 | 3.5 | 1.48749 / 70.2 | element 9 |
| 15 | 151.872 | 48.36 | air |  |
| 16 | 53.273 | 3.2 | 1.72825 / 28.5 | element 10 |
| 17 | 716.932 | 3.22 | air |  |
| 18 | -37.372 | 2 | 1.804 / 46.6 | element 11 |
| 19 | 49.181 | 3.64 | air |  |
| 20 | 48.497 | 4.9 | 1.51633 / 64.1 | element 12 |
| 21 | -97.142 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Tables 3 and 4 in text.md |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | Tables 3 and 4 in text.md |
| f_3 | focal length | position 3 | 200 | mm | 0.8 | printed | Tables 3 and 4 in text.md |
| f_4 | focal length | position 4 | 250 | mm | 1 | printed | Tables 3 and 4 in text.md |
| f_5 | focal length | position 5 | 300 | mm | 1.2 | printed | Tables 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The second lens group moves sideways to keep the picture still when the camera shakes. The table
  shows it centred.
- The table was read by an AI from the text of the patent and traced before it was taken.
