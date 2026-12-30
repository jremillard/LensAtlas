# Telephoto lens, 14 elements, 180 mm, f/3.5

- lens: US9134515B2/embodiment-3
- source: US9134515B2
- example: Embodiment 3, in text.md
- type: telephoto lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 180
- f_number: 3.5
- half_field_deg: 6.85
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and optical apparatus".
It has 14 elements with spherical surfaces only. The focal length is 180 mm at f/3.5, with a half
field of 6.85 degrees. The table gives it focused at infinity and at 2 near distances, to a
magnification of -1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.85 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d12 | d17 | d18 | d23 |
|---|---|---|---|---|---|
| 1 | infinity | 4.6 | 29.87 | 20.17 | 26.46 |
| 2 | 439.78 | 19.25 | 15.22 | 10.69 | 35.94 |
| 3 | 266.78 | 32.14 | 2.33 | 1.5 | 45.13 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.997 | 9.43 | 1.48749 / 70.2 | element 1 |
| 2 | -73.568 | 2.52 | air |  |
| 3 | -67.743 | 1.99 | 1.8 / 29.9 | element 2 |
| 4 | 241.712 | 2.75 | air |  |
| 5 | 334.45 | 4.54 | 1.80518 / 25.4 | element 3 |
| 6 | -164.182 | 0.5 | air |  |
| 7 | 58.789 | 8.26 | 1.497 / 81.5 | element 4 |
| 8 | -371.103 | 0.79 | air |  |
| 9 | 66.071 | 1.99 | 1.804 / 46.6 | element 5 |
| 10 | 31.478 | 1.05 | air |  |
| 11 | 32.198 | 8.68 | 1.48749 / 70.2 | element 6 |
| 12 | 169.268 | d12 | air |  |
| 13 | -265.243 | 1.6 | 1.72916 / 54.7 | element 7 |
| 14 | 54.68 | 4.3 | air |  |
| 15 | -159.871 | 1.6 | 1.62041 / 60.3 | element 8 |
| 16 | 47.041 | 4.78 | 1.80518 / 25.4 | element 9 |
| 17 | 505.044 | d17 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 46.61 | 6.11 | 1.713 / 53.9 | element 10 |
| 20 | -221.183 | 0.29 | air |  |
| 21 | 44.068 | 7.79 | 1.497 / 81.5 | element 11 |
| 22 | -47.056 | 2 | 1.56732 / 42.8 | element 12 |
| 23 | 24.271 | d23 | air |  |
| 24 | -33.708 | 2.5 | 1.7725 / 49.6 | element 13 |
| 25 | -186.055 | 5 | air |  |
| 26 | 178.323 | 5.67 | 1.63854 / 55.4 | element 14 |
| 27 | -57.586 | 59.77 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 180 | mm | 0.72 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 59.77 | mm | 0.239 | printed | lens table of Embodiment 3 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | lens table of Embodiment 3 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.01 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 12, 17, 18, 23 of the patent change with the object distance. The table
  gives all printed settings.
- The object distance of the near settings is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
