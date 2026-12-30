# Zoom lens, 13 elements, 100 to 280 mm, f/4 to 4.5

- lens: US4586793A/example-3
- source: US4586793A
- example: Numerical Example 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 280
- f_number: 4 to 4.5
- half_field_deg: 36.65 to 14.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for 35 mm cameras, with a negative front group and a positive rear group. A
rear part of the second group moves alone for focusing, so little weight has to move. It has 13
elements. The focal length is 100 to 280 mm at f/4 to f/4.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d26 |
|---|---|---|---|---|---|
| 1 | 100 | 4 | 36.65 | 140.8 | 130.75 |
| 2 | 176.61 | not given | not given | 46.42 | 192.46 |
| 3 | 280 | 4.5 | 14.75 | 0.92 | 275.78 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 476.533 | 18.37 | 1.60311 / 60.7 | element 1 |
| 2 | -31427.113 | 0.46 | air |  |
| 3 | 265.367 | 6.74 | 1.804 / 46.6 | element 2 |
| 4 | 74.316 | 30.68 | air |  |
| 5 | 1359.336 | 14.41 | 1.63636 / 35.4 | element 3 |
| 6 | -204.127 | 1.18 | air |  |
| 7 | -196.061 | 4.43 | 1.804 / 46.6 | element 4 |
| 8 | 292.534 | 4.4 | air |  |
| 9 | 120.943 | 11.49 | 1.80518 / 25.4 | element 5 |
| 10 | 239.607 | d10 | air |  |
| 11 | 154.329 | 10.34 | 1.713 / 53.8 | element 6 |
| 12 | -2409.517 | 0.24 | air |  |
| 13 | 88.781 | 10.51 | 1.7725 / 49.6 | element 7 |
| 14 | 174.94 | 9.73 | air |  |
| 15 | infinity | 0 | air | stop |
| 16 | 89.161 | 9.3 | 1.713 / 53.8 | element 8 |
| 17 | 172.033 | 2.99 | air |  |
| 18 | 1281.339 | 7.48 | 1.84666 / 23.9 | element 9 |
| 19 | 59.078 | 10.56 | air |  |
| 20 | 231.158 | 14.38 | 1.762 / 40.1 | element 10 |
| 21 | -165.225 | 0.57 | air |  |
| 22 | -1151.822 | 5.37 | 1.56732 / 42.8 | element 11 |
| 23 | -359.383 | 4.04 | 1.79952 / 42.2 | element 12 |
| 24 | 185.2 | 10.35 | air |  |
| 25 | 269.834 | 7.01 | 1.6668 / 33 | element 13 |
| 26 | -564.432 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Numerical Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 130.75 | mm | 0.6 | printed | Numerical Example 3 in text.md |
| f_2 | focal length | position 2 | 176.61 | mm | 0.706 | printed | Numerical Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 192.46 | mm | 1.05966 | printed | Numerical Example 3 in text.md |
| f_3 | focal length | position 3 | 280 | mm | 1.12 | printed | Numerical Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 275.78 | mm | 1.68 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints no distance behind the stop (surface 15); it is 0, because the printed focal
  lengths and image distances then follow to a few hundredths.
- d21 = 0.57 is the setting for an object at infinity.
- F-number and field are printed for the ends of the range only.
- The table was read by an AI from the text of the patent and traced before it was taken.
