# Zoom lens, 10 elements, 100 to 194.6 mm, f/4

- lens: US4586793A/example-1
- source: US4586793A
- example: Numerical Example 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 194.6
- f_number: 4
- half_field_deg: 31 to 17.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for 35 mm cameras, with a negative front group and a positive rear group. A
rear part of the second group moves alone for focusing, so little weight has to move. It has 10
elements. The focal length is 100 to 194.6 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d21 |
|---|---|---|---|---|---|
| 1 | 100 | 4 | 31 | 68.18 | 115.07 |
| 2 | 147.8 | 4 | not given | 24.27 | 152.9 |
| 3 | 194.6 | 4 | 17.4 | 2.18 | 189.94 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 178.634 | 6.27 | 1.6968 / 55.5 | element 1 |
| 2 | 56.371 | 23.92 | air |  |
| 3 | -382.453 | 4.87 | 1.6968 / 55.5 | element 2 |
| 4 | 249.001 | 6.12 | air |  |
| 5 | 104.352 | 8.4 | 1.7552 / 27.5 | element 3 |
| 6 | 311.818 | d6 | air |  |
| 7 | 355.217 | 8.39 | 1.60311 / 60.7 | element 4 |
| 8 | -220.166 | 0.27 | air |  |
| 9 | 91.776 | 9.32 | 1.60311 / 60.7 | element 5 |
| 10 | 277.367 | 6.72 | air |  |
| 11 | infinity | 0 | air | stop |
| 12 | 73.036 | 10.49 | 1.58913 / 61 | element 6 |
| 13 | 329.914 | 2.28 | air |  |
| 14 | -490.027 | 17.11 | 1.84666 / 23.9 | element 7 |
| 15 | 61.576 | 3.83 | air |  |
| 16 | 166.722 | 12.06 | 1.7495 / 35.3 | element 8 |
| 17 | -109.306 | 2.47 | air |  |
| 18 | -1621.772 | 8.56 | 1.58144 / 40.7 | element 9 |
| 19 | 81.85 | 5.95 | air |  |
| 20 | 145.805 | 9.11 | 1.6727 / 32.1 | element 10 |
| 21 | 2517.126 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Numerical Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 115.07 | mm | 0.6 | printed | Numerical Example 1 in text.md |
| f_2 | focal length | position 2 | 147.8 | mm | 0.591 | printed | Numerical Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 152.9 | mm | 0.8868 | printed | Numerical Example 1 in text.md |
| f_3 | focal length | position 3 | 194.6 | mm | 0.778 | printed | Numerical Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 189.94 | mm | 1.1676 | printed | Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints no distance behind the stop (surface 11); it is 0, because the printed focal
  lengths and image distances then follow to a few hundredths.
- d17 = 2.47 is the setting for an object at infinity.
- F-number and field are printed for the ends of the range only.
- The table was read by an AI from the text of the patent and traced before it was taken.
