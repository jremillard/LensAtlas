# Zoom lens, 12 elements, 38.6216 to 121.2576 mm, f/4.4 to 9

- lens: US5717526A/embodiment-3
- source: US5717526A
- example: Embodiment 3, table 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.6216 to 121.2576
- f_number: 4.4 to 9
- half_field_deg: 29.655 to 9.815
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 12
elements with spherical surfaces only. The focal length is 38.6216 to 121.2576 mm at f/4.4 to 9,
with a half field of 29.655 to 9.815 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d10 | d12 | d16 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 38.6216 | 4.4 | 29.655 | 2.125 | 1.9563 | 5.0874 | 2.5813 | 15.9874 | 9.3749 |
| 2 | 75.0034 | 6.7 | 15.575 | 11.6744 | 3.1258 | 2.7483 | 3.7508 | 10.0306 | 27.2374 |
| 3 | 121.2576 | 9 | 9.815 | 18.8249 | 3.875 | 1.25 | 4.5 | 6.1617 | 45.8662 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.2715 | 4.25 | 1.5186 / 69.98 | element 1 |
| 2 | -42.2647 | 1.25 | 1.86074 / 23.01 | element 2 |
| 3 | -76.2109 | d3 | air |  |
| 4 | -41.297 | 1.125 | 1.835 / 42.97 | element 3 |
| 5 | 18.3384 | 0.875 | air |  |
| 6 | 17.3788 | 2.875 | 1.7552 / 27.53 | element 4 |
| 7 | -45.8149 | d7 | air |  |
| 8 | -21.3641 | 1.125 | 1.835 / 42.97 | element 5 |
| 9 | 96.8785 | 2 | 1.80518 / 25.46 | element 6 |
| 10 | 248.3984 | d10 | air |  |
| 11 | 93.3423 | 2.125 | 1.5168 / 64.1 | element 7 |
| 12 | -22.7568 | d12 | air |  |
| 13 | infinity | 2.25 | air | stop |
| 14 | 25.8792 | 3.75 | 1.5186 / 69.98 | element 8 |
| 15 | -13.2218 | 1.125 | 1.80458 / 25.5 | element 9 |
| 16 | -27.2308 | d16 | air |  |
| 17 | -121.0199 | 3.375 | 1.86074 / 23.01 | element 10 |
| 18 | -22.6986 | 0.792 | air |  |
| 19 | -34.918 | 1.25 | 1.835 / 42.97 | element 11 |
| 20 | 202.4224 | 4.734 | air |  |
| 21 | -12.6629 | 1.375 | 1.835 / 42.97 | element 12 |
| 22 | -43.6478 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.6216 | mm | 0.154 | printed | Embodiment 3, table 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.3749 | mm | 0.2317296 | printed | Embodiment 3, table 3 in text.md |
| f_2 | focal length | position 2 | 75.0034 | mm | 0.3 | printed | Embodiment 3, table 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 27.2374 | mm | 0.4500204 | printed | Embodiment 3, table 3 in text.md |
| f_3 | focal length | position 3 | 121.2576 | mm | 0.485 | printed | Embodiment 3, table 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 45.8662 | mm | 0.7275456 | printed | Embodiment 3, table 3 in text.md |
| f_5 | focal length of the fifth lens unit, surfaces 14 to 16 |  | 36.266 | mm | 0.145 | printed | condition corresponding values below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected: from surface 13 on, the thicknesses stand one line too low in the print, and
  the last values of the variable spaces d12 (4.500) and d16 (6.161) fill the gaps. They are moved
  up by one line: d13 2.250, d14 3.750, d17 3.375, d18 0.792, d19 1.250, d20 4.734.
- The two thicknesses that fell out, d15 and d21, are taken from the neighboring embodiments 4 and
  5: 1.125 and 1.375. With them the focal length of the fifth lens unit is 36.2656 (printed 36.266),
  and focal length and image distance follow at all three positions within 0.05 %. As printed, the
  focal length would be 34.6 to 85.2.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0045 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
