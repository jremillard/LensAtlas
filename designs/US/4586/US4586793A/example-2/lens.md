# Zoom lens, 11 elements, 100 to 192.17 mm, f/4

- lens: US4586793A/example-2
- source: US4586793A
- example: Numerical Example 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 192.17
- f_number: 4
- half_field_deg: 31 to 17.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for 35 mm cameras, with a negative front group and a positive rear group. A
rear part of the second group moves alone for focusing, so little weight has to move. It has 11
elements. The focal length is 100 to 192.17 mm at f/4.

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

| position | focal length | F-number | half field (deg) | d6 | d22 |
|---|---|---|---|---|---|
| 1 | 100 | 4 | 31 | 76.41 | 113.75 |
| 2 | 146.08 | 4 | not given | 27.96 | 150 |
| 3 | 192.17 | 4 | 17.4 | 2.75 | 186.25 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 161.365 | 7.77 | 1.65844 / 50.9 | element 1 |
| 2 | 56.458 | 21.2 | air |  |
| 3 | -257.404 | 6.1 | 1.6968 / 55.5 | element 2 |
| 4 | 125.942 | 6.02 | air |  |
| 5 | 101.936 | 14.35 | 1.68893 / 31.1 | element 3 |
| 6 | -806.464 | d6 | air |  |
| 7 | 137.406 | 9.21 | 1.61765 / 55 | element 4 |
| 8 | 1285.594 | 0.28 | air |  |
| 9 | 102.581 | 11.28 | 1.62299 / 58.2 | element 5 |
| 10 | 429.493 | 7.44 | air |  |
| 11 | infinity | 0 | air | stop |
| 12 | 60.525 | 12.75 | 1.60738 / 56.8 | element 6 |
| 13 | -6238.789 | 1.52 | air |  |
| 14 | -367.209 | 6.66 | 1.84666 / 23.9 | element 7 |
| 15 | 51.006 | 9.99 | air |  |
| 16 | 162.919 | 9.33 | 1.62004 / 36.3 | element 8 |
| 17 | -104.526 | 0.74 | air |  |
| 18 | 1325.943 | 5.51 | 1.56384 / 60.7 | element 9 |
| 19 | 88.568 | 8.33 | air |  |
| 20 | 151.114 | 6.39 | 1.62374 / 47.1 | element 10 |
| 21 | 56.652 | 10.7 | 1.62004 / 36.3 | element 11 |
| 22 | 705.265 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Numerical Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 113.75 | mm | 0.6 | printed | Numerical Example 2 in text.md |
| f_2 | focal length | position 2 | 146.08 | mm | 0.584 | printed | Numerical Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 150 | mm | 0.87648 | printed | Numerical Example 2 in text.md |
| f_3 | focal length | position 3 | 192.17 | mm | 0.769 | printed | Numerical Example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 186.25 | mm | 1.15302 | printed | Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints no distance behind the stop (surface 11); it is 0, because the printed focal
  lengths and image distances then follow to a few hundredths.
- d17 = 0.74 is the setting for an object at infinity.
- F-number and field are printed for the ends of the range only.
- The table was read by an AI from the text of the patent and traced before it was taken.
