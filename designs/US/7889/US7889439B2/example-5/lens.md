# Zoom lens, 14 elements, 30 to 107.09 mm, f/4.11 to 5.63

- lens: US7889439B2/example-5
- source: US7889439B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30 to 107.09
- f_number: 4.11 to 5.63
- half_field_deg: 15.97 to 4.395
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical device with zoom lens
system, and method of manufacturing zoom lens system". It has 14 elements with spherical surfaces
only. The focal length is 30 to 107.09 mm at f/4.11 to 5.63, with a half field of 15.97 to 4.395
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d25 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 30 | 4.11 | 15.97 | 2 | 9.6995 | 15.9954 | 0.51072 |
| 2 | 65.5 | 4.72 | 7.125 | 20.6855 | 5.0515 | 21.4733 | 0.511572 |
| 3 | 107.09 | 5.63 | 4.395 | 26.3023 | 1.5 | 28.9089 | 0.512224 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 227.3101 | 1.62 | 1.5168 / 64.1 | element 1 |
| 2 | -227.3101 | 4.72 | air |  |
| 3 | 39.0309 | 0.8 | 1.7847 / 26.29 | element 2 |
| 4 | 27.4849 | 3 | 1.49782 / 82.52 | element 3 |
| 5 | -296.1941 | d5 | air |  |
| 6 | 176.029 | 0.8 | 1.6968 / 55.53 | element 4 |
| 7 | 23.2355 | 1.15 | air |  |
| 8 | -31.8792 | 0.8 | 1.6968 / 55.53 | element 5 |
| 9 | 18.2337 | 1.96 | 1.84666 / 23.78 | element 6 |
| 10 | -194.396 | 1 | air |  |
| 11 | -17.427 | 0.8 | 1.72916 / 54.68 | element 7 |
| 12 | -262.9406 | d12 | air |  |
| 13 | infinity | 0.5 | air | stop |
| 14 | 148.4542 | 2.17 | 1.603 / 65.44 | element 8 |
| 15 | -21.3098 | 0.1 | air |  |
| 16 | 21.4676 | 3.22 | 1.497 / 81.54 | element 9 |
| 17 | -15.4535 | 0.8 | 1.80384 / 33.89 | element 10 |
| 18 | 86.3565 | 0.1 | air |  |
| 19 | 14.5468 | 2.7 | 1.618 / 63.33 | element 11 |
| 20 | -94.3058 | 8.91 | air |  |
| 21 | -30.7082 | 0.89 | 1.744 / 44.79 | element 12 |
| 22 | 7.282 | 3.5 | 1.61293 / 37 | element 13 |
| 23 | -16.5601 | 1.29 | air |  |
| 24 | -8.409 | 1.01 | 1.755 / 52.32 | element 14 |
| 25 | -13.6611 | d25 | air |  |
| 26 | infinity | 1 | 1.5168 / 64.12 |  |
| 27 | infinity | 1.5 | air |  |
| 28 | infinity | 1.87 | 1.5168 / 64.12 |  |
| 29 | infinity | 0.4 | air |  |
| 30 | infinity | 0.7 | 1.5168 / 64.12 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30 | mm | 0.12 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 65.5 | mm | 0.262 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 107.09 | mm | 0.428 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Corrected: d5 at position 3.** The patent prints 20.3023. This file has 26.3023: only that gives
  the printed focal length 107.09 and the printed total length 104.52.
