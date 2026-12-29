# Zoom lens, 13 elements, 29.02 to 101.6 mm, f/4.1 to 5.8

- lens: US5264965A/embodiment-4
- source: US5264965A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.02 to 101.6
- f_number: 4.1 to 5.8
- half_field_deg: 38 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements
with spherical surfaces only. The focal length is 29.02 to 101.6 mm at f/4.1 to 5.8, with a half
field of 38 to 11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 8, at the distance s8 in the table, from the Zemax file. The patent
  prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | s8 | d13 | d18 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29.02 | 4.1 | 38 | 42.9 | 41.4 | 2.42 | 15.09 | 40.22 |
| 2 | 57 | 4.9 | 20.7 | 14.11 | 12.61 | 9.18 | 8.33 | 53.04 |
| 3 | 101.6 | 5.8 | 11.9 | 2.9 | 1.4 | 15.11 | 2.4 | 76.73 |

The spaces d change between the positions. Their numbers are those of the surface before them. s8 is
the part of d8 in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 190 | 3.35 | 1.6968 / 55.5 | element 1 |
| 2 | -2060 | 0.1 | air |  |
| 3 | 107.46 | 1.4 | 1.7725 / 49.6 | element 2 |
| 4 | 25.2 | 8.75 | air |  |
| 5 | -90.036 | 1.2 | 1.7725 / 49.6 | element 3 |
| 6 | 44.7 | 0.1 | air |  |
| 7 | 39.01 | 4.85 | 1.84666 / 23.8 | element 4 |
| 8 | 646.382 | d8 | air |  |
| 9 | 55.762 | 4.3 | 1.618 / 63.4 | element 5 |
| 10 | -55.762 | 0.1 | air |  |
| 11 | 31.342 | 6.3 | 1.713 / 53.8 | element 6 |
| 12 | -31.342 | 1.1 | 1.80518 / 25.4 | element 7 |
| 13 | 85.68 | d13 | air |  |
| 14 | -520 | 3.9 | 1.80518 / 25.4 | element 8 |
| 15 | -14.9 | 1.1 | 1.834 / 37.2 | element 9 |
| 16 | 58.75 | 1 | air |  |
| 17 | -120 | 1.1 | 1.83481 / 42.7 | element 10 |
| 18 | 83.914 | d18 | air |  |
| 19 | 110 | 6.73 | 1.48749 / 70.2 | element 11 |
| 20 | -24.582 | 0.1 | air |  |
| 21 | 60.35 | 5.3 | 1.48749 / 70.2 | element 12 |
| 22 | -53.304 | 2.23 | air |  |
| 23 | -26.25 | 1.2 | 1.804 / 46.6 | element 13 |
| 24 | -94.754 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.02 | mm | 0.116 | printed | the lens table of Embodiment 4 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.22 | mm | 0.161 | printed | the lens table of Embodiment 4 |
| f_2 | focal length | position 2 | 57 | mm | 0.228 | printed | the lens table of Embodiment 4 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.04 | mm | 0.212 | printed | the lens table of Embodiment 4 |
| f_3 | focal length | position 3 | 101.6 | mm | 0.406 | printed | the lens table of Embodiment 4 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 76.73 | mm | 0.307 | printed | the lens table of Embodiment 4 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005264965_Example04P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
