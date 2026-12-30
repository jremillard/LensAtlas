# Zoom lens, 10 elements, 4.95 to 10.99 mm, f/1.59 to 1.77

- lens: US6396642B2/embodiment-3
- source: US6396642B2
- example: Embodiment 3 (table 3) in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.95 to 10.99
- f_number: 1.59 to 1.77
- half_field_deg: 52.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle zoom lens". It has 10
elements with spherical surfaces only. The focal length is 4.95 to 10.99 mm at f/1.59 to 1.77, with
a half field of 52.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d21 |
|---|---|---|---|---|---|---|
| 1 | 4.95 | 1.59 | 52.3 | 19.5 | 1.76 | 4.72 |
| 2 | 7.92 | not given | not given | 8.15 | 4.57 | 4.72 |
| 3 | 10.99 | 1.77 | not given | 2.87 | 7.47 | 4.72 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.13 | 1 | 1.76056 / 51.7 | element 1 |
| 2 | 17.07 | 3.55 | air |  |
| 3 | -92.54 | 1 | 1.71196 / 53.9 | element 2 |
| 4 | 22.89 | d4 | air |  |
| 5 | 36.7 | 2.38 | 1.81823 / 25.6 | element 3 |
| 6 | -20.2 | 1.36 | air |  |
| 7 | -10.86 | 2.97 | 1.81058 / 24.5 | element 4 |
| 8 | 29.8 | 1.43 | air |  |
| 9 | 74 | 3.77 | 1.80131 / 46.3 | element 5 |
| 10 | -12.58 | 0.1 | air |  |
| 11 | 13.28 | 2.92 | 1.80505 / 46.6 | element 6 |
| 12 | 35.67 | d12 | air |  |
| 13 | infinity | 2.06 | air | stop |
| 14 | -16.25 | 2.51 | 1.76572 / 26.8 | element 7 |
| 15 | 10.98 | 1.57 | air |  |
| 16 | 21.98 | 2.75 | 1.62906 / 55.9 | element 8 |
| 17 | -11.9 | 0.2 | air |  |
| 18 | 14.35 | 2.64 | 1.50005 / 64.9 | element 9 |
| 19 | -166.04 | 0 | air |  |
| 20 | infinity | 5 | 1.5168 / 64.2 | element 10 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.95 | mm | 0.0198 | printed | Embodiment 3 (table 3) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 4.72 | mm | 0.0297 | printed | Embodiment 3 (table 3) in text.md |
| f_2 | focal length | position 2 | 7.92 | mm | 0.0317 | printed | Embodiment 3 (table 3) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 4.72 | mm | 0.04752 | printed | Embodiment 3 (table 3) in text.md |
| f_3 | focal length | position 3 | 10.99 | mm | 0.044 | printed | Embodiment 3 (table 3) in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 4.72 | mm | 0.06594 | printed | Embodiment 3 (table 3) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives the F-number as "in the range 1.59-1.77" and the widest full field, 104.6 degrees.
- The last plane plate stands for the filter and the cover glass of the camera.
- The table was read by an AI from the text of the patent and traced before it was taken.
