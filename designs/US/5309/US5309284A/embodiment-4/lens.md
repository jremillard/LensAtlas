# Zoom lens, 16 elements, 82 to 196 mm, f/2.88

- lens: US5309284A/embodiment-4
- source: US5309284A
- example: Embodiment 4, table 4 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 82 to 196
- f_number: 2.88
- half_field_deg: 15.14 to 6.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Great relative aperture telephoto zoom lens". It
has 16 elements with spherical surfaces only. The focal length is 82 to 196 mm at f/2.88, with a
half field of 15.14 to 6.15 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d5 | d7 | d14 | d19 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 82 | 2.88 | 15.14 | 11.5679 | 1.584 | 3.8628 | 24.6582 | 18.3837 | 57.463 |
| 2 | 196 | 2.88 | 6.15 | 11.5679 | 1.584 | 40.5209 | 1.9164 | 4.4674 | 57.463 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.691 | 9 | 1.49782 / 82.6 | element 1 |
| 2 | -661.977 | d2 | air |  |
| 3 | 70.631 | 3.3 | 1.80458 / 25.5 | element 2 |
| 4 | 53.071 | 11.7 | 1.49782 / 82.6 | element 3 |
| 5 | 479.717 | d5 | air |  |
| 6 | 698.465 | 3.4 | 1.54814 / 45.9 | element 4 |
| 7 | 156.736 | d7 | air |  |
| 8 | -217.11 | 2 | 1.62041 / 60.3 | element 5 |
| 9 | 44.656 | 4.3 | air |  |
| 10 | -168.354 | 2 | 1.6516 / 58.5 | element 6 |
| 11 | 36.75 | 5.6 | 1.80458 / 25.5 | element 7 |
| 12 | 803.759 | 2.4 | air |  |
| 13 | -64.233 | 2.7 | 1.6935 / 53.8 | element 8 |
| 14 | 1198.177 | d14 | air |  |
| 15 | infinity | 3.8 | 1.51835 / 60.3 | element 9 |
| 16 | -95.162 | 0.2 | air |  |
| 17 | 124.565 | 7.8 | 1.51835 / 60.3 | element 10 |
| 18 | -43.834 | 2.3 | 1.80458 / 25.5 | element 11 |
| 19 | -91.709 | d19 | air |  |
| 20 | 35.812 | 7 | 1.49782 / 82.6 | element 12 |
| 21 | 100.998 | 0.2 | air |  |
| 22 | 43.073 | 5 | 1.53996 / 59.7 | element 13 |
| 23 | 70.176 | 1.5 | air |  |
| 24 | 61.484 | 3 | 1.80458 / 25.5 | element 14 |
| 25 | 33.838 | 17.3 | air |  |
| 26 | 72.257 | 5.7 | 1.62588 / 35.6 | element 15 |
| 27 | -60.146 | 3.84 | air |  |
| 28 | -33.527 | 3 | 1.744 / 45.1 | element 16 |
| 29 | -118.845 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | Embodiment 4, table 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 57.463 | mm | 0.492 | printed | Embodiment 4, table 4 in text.md |
| f_2 | focal length | position 2 | 196 | mm | 0.784 | printed | Embodiment 4, table 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 57.463 | mm | 1.176 | printed | Embodiment 4, table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is between the third and the fourth lens group. The space there
  changes with zooming and the place is not printed; surface 20, the front of the fourth group, is
  taken.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0082 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
