# Zoom lens, 16 elements, 52.468 mm, f/2.8

- lens: US20040042087A1/embodiment-3
- source: US20040042087A1
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 52.468
- f_number: 2.8
- half_field_deg: 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Large-aperture telephoto zoom lens". It
has 16 elements with spherical surfaces only. The focal length is 52.468 mm at f/2.8, with a half
field of 12.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 24, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.917 | 4.5 | 1.84666 / 23.78 | element 1 |
| 2 | 106.988 | 0.5 | air |  |
| 3 | 97.833 | 7.88 | 1.497 / 81.54 | element 2 |
| 4 | -1064.379 | 0.1 | air |  |
| 5 | 125.667 | 5.9 | 1.48749 / 70.23 | element 3 |
| 6 | 227.31 | 12.641 | air |  |
| 7 | 54.408 | 2.88 | 1.84666 / 23.78 | element 4 |
| 8 | 42.045 | 0.441 | air |  |
| 9 | 45.198 | 7.583 | 1.51633 / 64.14 | element 5 |
| 10 | 2046.151 | 1.08 | air |  |
| 11 | -655.523 | 2.22 | 1.883 / 40.76 | element 6 |
| 12 | 33.09 | 3.303 | air |  |
| 13 | -67.278 | 2 | 1.48749 / 70.23 | element 7 |
| 14 | 31.144 | 5.55 | 1.84666 / 23.78 | element 8 |
| 15 | -261.694 | 2.005 | air |  |
| 16 | -35.593 | 2 | 1.7725 / 49.6 | element 9 |
| 17 | -971.185 | 25.398 | air |  |
| 18 | 153.448 | 4.12 | 1.6968 / 55.53 | element 10 |
| 19 | -80.673 | 0.123 | air |  |
| 20 | 343.299 | 2.66 | 1.8061 / 40.92 | element 11 |
| 21 | 50.791 | 0.5 | air |  |
| 22 | 54.806 | 6.5 | 1.497 / 81.54 | element 12 |
| 23 | -54.806 | 1 | air |  |
| 24 | infinity | 1.29 | air | stop |
| 25 | 34.94 | 6.32 | 1.497 / 81.54 | element 13 |
| 26 | -179.799 | 0.928 | air |  |
| 27 | -68.958 | 2.62 | 1.64769 / 33.79 | element 14 |
| 28 | 121.068 | 28.111 | air |  |
| 29 | 141.931 | 5.01 | 1.6516 / 58.55 | element 15 |
| 30 | -49.033 | 11.765 | air |  |
| 31 | -28.987 | 1.88 | 1.83481 / 42.72 | element 16 |
| 32 | -53.512 | 30.91 | air |  |
| 33 | infinity | 4 | 1.51633 / 64.14 |  |
| 34 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 52.468 | mm | 0.21 | printed | the lens table of Embodiment 3 |
| ih | image height of the chief ray, magnitude | 12.2 deg | 11.14 | mm | 0.223 | printed | the lens table of Embodiment 3 |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20040042087_Example03P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- The patent also prints the spaces of the other zoom positions: d6 = 12.641, 56.311, 75.231; d10 =
  1.08, 4.039, 5.286; d17 = 25.398, 16.644, 1; d23 = 1, 5.932, 1; d32 = 30.91, 34.733, 55.298.
