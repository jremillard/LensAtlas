# Camera lens, 10 elements, 18.4 mm, f/1.41

- lens: US8089708B2/embodiment-3
- source: US8089708B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.4
- f_number: 1.41
- half_field_deg: 25.14
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Lens system, optical device with lens system,
and method of manufacturing lens system". It has 10 elements with spherical surfaces only. The focal
length is 18.4 mm at f/1.41, with a half field of 25.14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.145 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -188.2024 | 0.8 | 1.72916 / 54.68 | element 1 |
| 2 | 18.1673 | 4.2292 | air |  |
| 3 | 22.445 | 5.3522 | 1.7725 / 49.6 | element 2 |
| 4 | -56.7984 | 0.2 | air |  |
| 5 | 21.4436 | 2.4934 | 1.834 / 37.16 | element 3 |
| 6 | 43.7411 | 0.4192 | air |  |
| 7 | 17.9535 | 5.2572 | 1.60311 / 60.64 | element 4 |
| 8 | -15.4934 | 0.8 | 1.61293 / 37 | element 5 |
| 9 | 9.2953 | 2.7 | air |  |
| 10 | infinity | 3.96 | air | stop |
| 11 | -7.6612 | 0.8 | 1.84666 / 23.78 | element 6 |
| 12 | -72.7188 | 3.0963 | 1.883 / 40.76 | element 7 |
| 13 | -12.3644 | 0.2 | air |  |
| 14 | -51.3524 | 2.5665 | 1.816 / 46.62 | element 8 |
| 15 | -20.0394 | 0.2 | air |  |
| 16 | 133.2347 | 2.5741 | 1.755 / 52.32 | element 9 |
| 17 | -48.2728 | 0.2 | air |  |
| 18 | 37.5368 | 2.7066 | 1.72916 / 54.68 | element 10 |
| 19 | -454.7809 | 7.5 | air |  |
| 20 | infinity | 1 | 1.5168 / 64.1 |  |
| 21 | infinity | 1.5 | air |  |
| 22 | infinity | 1.87 | 1.5168 / 64.1 |  |
| 23 | infinity | 0.4 | air |  |
| 24 | infinity | 0.7 | 1.5168 / 64.1 |  |
| 25 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.4 | mm | 0.0736 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 25.145 deg | 8.5 | mm | 0.17 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
