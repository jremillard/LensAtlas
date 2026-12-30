# Zoom lens, 14 elements, 30 to 107.09 mm, f/4.14 to 5.75

- lens: US8807854B2/embodiment-2
- source: US8807854B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30 to 107.09
- f_number: 4.14 to 5.75
- half_field_deg: 15.95 to 4.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Camera system, interchangeable lens and method of
manufacturing interchangeable lens". It has 14 elements with spherical surfaces only. The focal
length is 30 to 107.09 mm at f/4.14 to 5.75, with a half field of 15.95 to 4.39 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d25 |
|---|---|---|---|---|---|---|
| 1 | 30 | 4.14 | 15.945 | 2 | 9.6402 | 16.8184 |
| 2 | 65.5 | 4.85 | 7.12 | 20.3065 | 5.2156 | 22.2346 |
| 3 | 107.09 | 5.75 | 4.395 | 25.6415 | 1.8304 | 29.9867 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 346.7451 | 0.95 | 1.834 / 37.16 | element 1 |
| 2 | 54.0425 | 3 | 1.49782 / 82.52 | element 2 |
| 3 | -63.5775 | 4.1293 | air |  |
| 4 | 36.4849 | 2.35 | 1.49782 / 82.52 | element 3 |
| 5 | 474.1283 | d5 | air |  |
| 6 | -81.0984 | 0.8 | 1.6968 / 55.53 | element 4 |
| 7 | 35.2884 | 0.85 | air |  |
| 8 | -45.4861 | 0.8 | 1.6968 / 55.53 | element 5 |
| 9 | 15.4621 | 2.2 | 1.84666 / 23.78 | element 6 |
| 10 | 242.873 | 0.95 | air |  |
| 11 | -19.8007 | 0.8 | 1.72916 / 54.68 | element 7 |
| 12 | 405.4435 | d12 | air |  |
| 13 | infinity | 0.5 | air | stop |
| 14 | 348.1094 | 2.15 | 1.60311 / 60.64 | element 8 |
| 15 | -21.6711 | 0.1 | air |  |
| 16 | 18.4392 | 3.3 | 1.49782 / 82.52 | element 9 |
| 17 | -15.2984 | 0.8 | 1.80384 / 33.89 | element 10 |
| 18 | 95.0246 | 0.1 | air |  |
| 19 | 14.4846 | 2.7 | 1.603 / 65.44 | element 11 |
| 20 | -68.6868 | 8.55 | air |  |
| 21 | -28.4844 | 0.8 | 1.74399 / 44.79 | element 12 |
| 22 | 6.8364 | 3.75 | 1.61293 / 37 | element 13 |
| 23 | -14.9063 | 0.84 | air |  |
| 24 | -8.3732 | 1.15 | 1.788 / 47.37 | element 14 |
| 25 | -15.072 | d25 | air |  |
| 26 | infinity | 1 | 1.5168 / 64.12 |  |
| 27 | infinity | 1.5 | air |  |
| 28 | infinity | 1.87 | 1.5168 / 64.12 |  |
| 29 | infinity | 0.4 | air |  |
| 30 | infinity | 0.7 | 1.5168 / 64.12 |  |
| 31 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30 | mm | 0.12 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 21.57 | mm | 0.0863 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 65.5 | mm | 0.262 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 26.99 | mm | 0.108 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 107.09 | mm | 0.428 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 34.74 | mm | 0.139 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
