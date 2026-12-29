# Zoom lens, 15 elements, 28.8 to 83.3 mm, f/3.5 to 4

- lens: US4806000A/embodiment-1
- source: US4806000A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28.8 to 83.3
- f_number: 3.5 to 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens capable of macro photography". It has 15
elements with spherical surfaces only. The focal length is 28.8 to 83.3 mm at f/3.5 to 4. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 15, at the distance s15 in the table, from the Zemax file. The patent
  prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d15 | s15 | d20 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.5 | not given | 41.311 | 2.945 | 1.945 | 19.92 | 39.287 |
| 2 | 83.3 | 4 | not given | 0.835 | 20.744 | 19.744 | 2.12 | 57.087 |

The spaces d change between the positions. Their numbers are those of the surface before them. s15 is
the part of d15 in front of the stop.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.991 | 3 | 1.48749 / 70.2 | element 1 |
| 2 | 431.194 | 0.1 | air |  |
| 3 | 75.043 | 1.7 | 1.717 / 48.1 | element 2 |
| 4 | 25.703 | 7.9 | air |  |
| 5 | -1130.61 | 1.2 | 1.79668 / 45.5 | element 3 |
| 6 | 29.317 | 3.9 | 1.80458 / 25.5 | element 4 |
| 7 | 56.658 | 0.25 | air |  |
| 8 | 34.009 | 2.4 | 1.86074 / 23 | element 5 |
| 9 | 47.268 | d9 | air |  |
| 10 | 36.551 | 1.2 | 1.86074 / 23 | element 6 |
| 11 | 22.699 | 7.4 | 1.48749 / 70.2 | element 7 |
| 12 | -29.749 | 1.2 | 1.58144 / 40.8 | element 8 |
| 13 | -52.051 | 0.1 | air |  |
| 14 | 32.773 | 3.6 | 1.60311 / 60.7 | element 9 |
| 15 | -1305.526 | d15 | air |  |
| 16 | -100.418 | 1.9 | 1.7847 / 26.1 | element 10 |
| 17 | -32.631 | 1 | 1.5168 / 64.1 | element 11 |
| 18 | 410.041 | 1.3 | air |  |
| 19 | -51.601 | 1.2 | 1.51835 / 60.3 | element 12 |
| 20 | 36.052 | d20 | air |  |
| 21 | 849.83 | 5.4 | 1.58913 / 61.2 | element 13 |
| 22 | -29.228 | 0.1 | air |  |
| 23 | 94.23 | 3.7 | 1.6228 / 57 | element 14 |
| 24 | -70.653 | 2.7 | air |  |
| 25 | -29.86 | 1.2 | 1.79504 / 28.6 | element 15 |
| 26 | -156.189 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | the lens table of Embodiment 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.287 | mm | 0.157 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 83.3 | mm | 0.333 | printed | the lens table of Embodiment 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.087 | mm | 0.228 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004806000_Example01P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- An AI read the variable spaces from the text of the patent.
