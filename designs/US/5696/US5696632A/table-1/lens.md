# Zoom lens, 11 elements, 38.7954 to 122.0381 mm, f/4.1 to 9

- lens: US5696632A/table-1
- source: US5696632A
- example: Table 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.7954 to 122.0381
- f_number: 4.1 to 9
- half_field_deg: 28.91 to 9.77
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens capable of focusing at close range". It
has 11 elements with spherical surfaces only. The focal length is 38.7954 to 122.0381 mm at f/4.1 to
9, with a half field of 28.91 to 9.77 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.7954 | 4.1 | 28.91 | 2.1349 | 4.2006 | 2.7063 | 14.7396 | 9.4931 |
| 2 | 70.7749 | 6.2 | 16.38 | 12.149 | 3.2076 | 3.6993 | 7.3793 | 28.3747 |
| 3 | 122.0381 | 9 | 9.77 | 18.9058 | 1.8837 | 5.0232 | 2.7127 | 54.8313 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.387 | 4.27 | 1.5186 / 69.98 | element 1 |
| 2 | -40.1459 | 1.26 | 1.86074 / 23.01 | element 2 |
| 3 | -65.682 | d3 | air |  |
| 4 | -36.446 | 1.13 | 1.77279 / 49.45 | element 3 |
| 5 | 23.035 | 0.88 | air |  |
| 6 | 18.0899 | 2.89 | 1.72825 / 28.34 | element 4 |
| 7 | -81.9223 | 0.75 | air |  |
| 8 | -20.3912 | 1.13 | 1.77279 / 49.45 | element 5 |
| 9 | -843.303 | d9 | air |  |
| 10 | 166.8174 | 2.13 | 1.5168 / 64.1 | element 6 |
| 11 | -20.9749 | d11 | air |  |
| 12 | infinity | 2.26 | air | stop |
| 13 | 27.6028 | 3.77 | 1.56384 / 60.69 | element 7 |
| 14 | -11.9399 | 1.13 | 1.80458 / 25.5 | element 8 |
| 15 | -28.6707 | d15 | air |  |
| 16 | -56.5292 | 3.39 | 1.80458 / 25.5 | element 9 |
| 17 | -17.7056 | 0.63 | air |  |
| 18 | -22.6944 | 1.26 | 1.79668 / 45.37 | element 10 |
| 19 | -63.674 | 3.77 | air |  |
| 20 | -13.283 | 1.38 | 1.77279 / 49.45 | element 11 |
| 21 | -117.2884 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.7954 | mm | 0.155 | printed | Table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.4931 | mm | 0.2327724 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 70.7749 | mm | 0.283 | printed | Table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 28.3747 | mm | 0.4246494 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 122.0381 | mm | 0.488 | printed | Table 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 54.8313 | mm | 0.7322286 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of surface 2 is printed as 1.867074, one digit too many. Used here: 1.86074 with Abbe
  number 23.01, as in table 2. The focal lengths then follow within 0.15 %.
- The patent also gives five more zoom positions between these and the shifts for near focusing by
  the second group; see the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
