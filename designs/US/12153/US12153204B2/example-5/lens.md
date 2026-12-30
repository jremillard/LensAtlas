# Endoscope objective, 10 elements, 1 to 1.071 mm, f/9.15 to 12.41

- lens: US12153204B2/example-5
- source: US12153204B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.071
- f_number: 9.15 to 12.41
- half_field_deg: 72.5 to 62.8
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by FUJIFILM Corporation from the patent "Objective lens for endoscope and
endoscope". It has 10 elements with spherical surfaces only. The focal length is 1 to 1.071 mm at
f/9.15 to 12.41, with a half field of 72.5 to 62.8 degrees. A lens group inside moves to focus from
far to near. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d10 | d13 |
|---|---|---|---|---|---|---|
| 1 | 1 | 9.15 | 72.5 | 14.613 | 0.343 | 0.831 |
| 2 | 1.071 | 12.41 | 62.8 | 1.927 | 1.003 | 0.17 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.379 | 1.88299 / 40.78 | element 1 |
| 2 | 1.314 | 0.644 | air |  |
| 3 | infinity | 0.325 | 2.001 / 29.13 | plane plate |
| 4 | infinity | 0.206 | air |  |
| 5 | -25.34 | 0.65 | 1.80264 / 47.74 | element 2 |
| 6 | -1.509 | 0.336 | 1.43875 / 94.66 | element 3 |
| 7 | 1.041 | 1.461 | air |  |
| 8 | 2.486 | 0.698 | 1.497 / 81.54 | element 4 |
| 9 | -1.764 | 0.539 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -1.753 | 0.357 | 1.89286 / 20.36 | element 5 |
| 12 | -0.613 | 0.271 | 2.00069 / 25.46 | element 6 |
| 13 | -2.119 | d13 | air |  |
| 14 | -3.502 | 0.433 | 1.497 / 81.54 | element 7 |
| 15 | -1.502 | 0.108 | air |  |
| 16 | -17.919 | 0.606 | 1.43875 / 94.66 | element 8 |
| 17 | -1.164 | 0.325 | 1.94595 / 17.98 | element 9 |
| 18 | -1.895 | 1.126 | air |  |
| 19 | infinity | 1.732 | 1.88299 / 40.78 | plane plate |
| 20 | infinity | 1.732 | 1.88299 / 40.78 | plane plate |
| 21 | infinity | 0.433 | 1.47144 / 65.41 | element 10 |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 12 in text.md |
| f_2 | focal length | position 2 | 1.071 | mm | 0.004 | printed | Table 12 in text.md |
| bf_1 | paraxial image distance from the last surface of the table | position 1 | 0.433 | mm | 0.015 | printed | Table 11 in text.md |
| bf_2 | paraxial image distance from the last surface of the table | position 2 | 0.433 | mm | 0.015 | printed | Table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first position is focused on the farthest point, the second on the nearest point.
- Half image height as printed: 1.182 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
