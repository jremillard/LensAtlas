# Zoom lens, 17 elements, 51.909 to 193.211 mm, f/4.12 to 5.77

- lens: US20110157719A1/embodiment-4
- source: US20110157719A1
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.909 to 193.211
- f_number: 4.12 to 5.77
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "ZOOM LENS AND PHOTOGRAPHING APPARATUS
HAVING THE SAME". It has 17 elements with spherical surfaces only. The focal length is 51.909 to
193.211 mm at f/4.12 to 5.77. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 20, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 51.909 | 4.12 | not given | 3.998 | 21.801 | 8.63 | 17.656 |
| 2 | 80.123 | 4.7 | not given | 27.415 | 15.717 | 6.98 | 25.39 |
| 3 | 193.211 | 5.77 | not given | 60.536 | 1.5 | 8.672 | 37.916 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 682.727 | 1.3 | 1.80518 / 25.5 | element 1 |
| 2 | 190.659 | 3.9 | 1.48749 / 70.4 | element 2 |
| 3 | -178.208 | 0.1 | air |  |
| 4 | 67.542 | 3.71 | 1.497 / 81.6 | element 3 |
| 5 | 222.157 | d5 | air |  |
| 6 | -195.946 | 1.2 | 1.83481 / 42.7 | element 4 |
| 7 | 25.905 | 1.44 | air |  |
| 8 | 27.146 | 2.68 | 1.84666 / 23.8 | element 5 |
| 9 | 67.921 | 4.37 | air |  |
| 10 | -52.368 | 1.2 | 1.883 / 40.8 | element 6 |
| 11 | 57.368 | 2.23 | 1.84666 / 23.8 | element 7 |
| 12 | -630.28 | d12 | air |  |
| 13 | 58.642 | 2.83 | 1.834 / 37.3 | element 8 |
| 14 | -87.116 | 0.1 | air |  |
| 15 | 24.325 | 3.27 | 1.497 / 81.6 | element 9 |
| 16 | 116.244 | 3.18 | air |  |
| 17 | 23.587 | 3.78 | 1.48749 / 70.4 | element 10 |
| 18 | -50.181 | 1 | 1.84666 / 23.8 | element 11 |
| 19 | 23.263 | 2.74 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | 158.968 | 3.67 | 1.7495 / 35 | element 12 |
| 22 | -12.33 | 0.8 | 1.834 / 37.3 | element 13 |
| 23 | -38.046 | 1.696 | air |  |
| 24 | -30.423 | 1.6 | 1.69895 / 30.1 | element 14 |
| 25 | -18.589 | 2.82 | air |  |
| 26 | -17.901 | 0.8 | 1.83481 / 42.7 | element 15 |
| 27 | -92.802 | 14.826 | air |  |
| 28 | -20.79 | 1.2 | 1.618 / 63.4 | element 16 |
| 29 | -57.361 | 0.1 | air |  |
| 30 | 403.359 | 2.53 | 1.8061 / 33.3 | element 17 |
| 31 | -53.208 | d31 | air |  |
| 32 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 33 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.909 | mm | 0.208 | printed | the lens table of Embodiment 4 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53 | mm | 0.026 | printed | the lens table of Embodiment 4 |
| f_2 | focal length | position 2 | 80.123 | mm | 0.32 | printed | the lens table of Embodiment 4 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53 | mm | 0.0401 | printed | the lens table of Embodiment 4 |
| f_3 | focal length | position 3 | 193.211 | mm | 0.773 | printed | the lens table of Embodiment 4 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53 | mm | 0.0966 | printed | the lens table of Embodiment 4 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20110157719_Example04P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
