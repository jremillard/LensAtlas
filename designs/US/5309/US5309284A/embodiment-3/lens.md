# Zoom lens, 16 elements, 82 to 196 mm, f/2.88

- lens: US5309284A/embodiment-3
- source: US5309284A
- example: Embodiment 3, table 3 in text.md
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
| 1 | 82 | 2.88 | 15.14 | 11.5124 | 1.7464 | 3.6885 | 25.2046 | 18.0534 | 55.5654 |
| 2 | 196 | 2.88 | 6.15 | 11.5124 | 1.7464 | 40.347 | 2.4627 | 4.1368 | 55.5654 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.844 | 9 | 1.49782 / 82.6 | element 1 |
| 2 | -626.477 | d2 | air |  |
| 3 | 71.341 | 3.3 | 1.80458 / 25.5 | element 2 |
| 4 | 53.845 | 11.7 | 1.49782 / 82.6 | element 3 |
| 5 | 496.989 | d5 | air |  |
| 6 | 776.214 | 3.4 | 1.54814 / 45.9 | element 4 |
| 7 | 160.373 | d7 | air |  |
| 8 | -230.819 | 2 | 1.64 / 60 | element 5 |
| 9 | 47.716 | 5.2 | air |  |
| 10 | -103.789 | 2 | 1.64 / 60 | element 6 |
| 11 | 41.122 | 5.6 | 1.7847 / 26.1 | element 7 |
| 12 | -1618.243 | 2.5 | air |  |
| 13 | -69.912 | 2.5 | 1.64 / 60 | element 8 |
| 14 | 533.755 | d14 | air |  |
| 15 | infinity | 3.8 | 1.51835 / 60.3 | element 9 |
| 16 | -105.011 | 0.2 | air |  |
| 17 | 120.951 | 7.8 | 1.51835 / 60.3 | element 10 |
| 18 | -42.049 | 2.3 | 1.80458 / 25.5 | element 11 |
| 19 | -87.139 | d19 | air |  |
| 20 | 33.95 | 7 | 1.49782 / 82.6 | element 12 |
| 21 | 96.663 | 0.2 | air |  |
| 22 | 48.492 | 5 | 1.53996 / 59.7 | element 13 |
| 23 | 75.627 | 1.5 | air |  |
| 24 | 66.027 | 3 | 1.80458 / 25.5 | element 14 |
| 25 | 37.614 | 17.6 | air |  |
| 26 | 66.518 | 5.5 | 1.62588 / 35.6 | element 15 |
| 27 | -70.641 | 4.45 | air |  |
| 28 | -31.553 | 3 | 1.79668 / 45.4 | element 16 |
| 29 | -98.825 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82 | mm | 0.328 | printed | Embodiment 3, table 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 55.5654 | mm | 0.492 | printed | Embodiment 3, table 3 in text.md |
| f_2 | focal length | position 2 | 196 | mm | 0.784 | printed | Embodiment 3, table 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 55.5654 | mm | 1.176 | printed | Embodiment 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is between the third and the fourth lens group. The space there
  changes with zooming and the place is not printed; surface 20, the front of the fourth group, is
  taken.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0067 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
