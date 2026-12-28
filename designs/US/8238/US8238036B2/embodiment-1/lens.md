# Zoom lens, 17 elements, 51.71 to 193.01 mm, f/4.07 to 5.8

- lens: US8238036B2/embodiment-1
- source: US8238036B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51.71 to 193.01
- f_number: 4.07 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and photographing apparatus
having the same". It has 17 elements with spherical surfaces only. The focal length is 51.71 to
193.01 mm at f/4.07 to 5.8. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 51.71 | 4.07 | not given | 1.72 | 21.336 | 13.128 | 17.637 |
| 2 | 80 | 4.45 | not given | 24.676 | 16.243 | 13.082 | 22.633 |
| 3 | 193.01 | 5.8 | not given | 50 | 3 | 16.71 | 36.645 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 176.484 | 1.3 | 1.80518 / 25.5 | element 1 |
| 2 | 102.46 | 4.5 | 1.48749 / 70.4 | element 2 |
| 3 | -233.768 | 0.1 | air |  |
| 4 | 95.195 | 3.59 | 1.497 / 81.6 | element 3 |
| 5 | 2479.446 | d5 | air |  |
| 6 | -219.98 | 1.2 | 1.83481 / 42.7 | element 4 |
| 7 | 25.529 | 2.18 | air |  |
| 8 | 26.817 | 2.5 | 1.84666 / 23.8 | element 5 |
| 9 | 53.283 | 4.36 | air |  |
| 10 | -48.385 | 1.2 | 1.83481 / 42.7 | element 6 |
| 11 | 40.407 | 2.66 | 1.84666 / 23.8 | element 7 |
| 12 | -4303.71 | d12 | air |  |
| 13 | 71.627 | 2.77 | 1.8061 / 33.3 | element 8 |
| 14 | -95.087 | 0.1 | air |  |
| 15 | 27.514 | 4.07 | 1.497 / 81.6 | element 9 |
| 16 | -155.043 | 2.31 | air |  |
| 17 | 28.497 | 4.1 | 1.48749 / 70.4 | element 10 |
| 18 | -37.591 | 1 | 1.84666 / 23.8 | element 11 |
| 19 | 34.126 | 2.53 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | 99.206 | 2.67 | 1.62588 / 35.7 | element 12 |
| 22 | -18.227 | 0.59 | air |  |
| 23 | -16.616 | 0.8 | 1.834 / 37.3 | element 13 |
| 24 | -32.731 | 1.5 | air |  |
| 25 | -67.417 | 1.91 | 1.69895 / 30.1 | element 14 |
| 26 | -19.245 | 1.11 | air |  |
| 27 | -19.063 | 0.8 | 1.83481 / 42.7 | element 15 |
| 28 | 83.489 | 13.502 | air |  |
| 29 | -14.921 | 1.2 | 1.618 / 63.4 | element 16 |
| 30 | -29.934 | 0.1 | air |  |
| 31 | 157.282 | 2.65 | 1.834 / 37.3 | element 17 |
| 32 | -58.375 | d32 | air |  |
| 33 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 34 | infinity | 0.54 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.71 | mm | 0.207 | printed | the lens table of Embodiment 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.54 | mm | 0.0259 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 80 | mm | 0.32 | printed | the lens table of Embodiment 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.54 | mm | 0.04 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 193.01 | mm | 0.772 | printed | the lens table of Embodiment 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.54 | mm | 0.0965 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08238036-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 6: 219.98 here, 218.98 there.
- **Doubtful values:** the table gives other values than these: `bf_1` (calculated 0.581259), `bf_2`
  (calculated 0.591493). A number in the table or the printed value may be misprinted, or it is
  rounded differently.
