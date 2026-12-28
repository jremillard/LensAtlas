# Telephoto lens, 16 elements, 391.976 mm, f/4.02

- lens: US9042038B2/embodiment-1
- source: US9042038B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 391.976
- f_number: 4.02
- half_field_deg: 1.58
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electronics Co., Ltd. from the patent "Telephoto lens system and
electronic apparatus having the same". It has 16 elements with spherical surfaces only. The focal
length is 391.976 mm at f/4.02, with a half field of 1.58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.577 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 467.108 | 10 | 1.48749 / 70.44 | element 1 |
| 2 | -467.108 | 0.2 | air |  |
| 3 | 90.944 | 17 | 1.497 / 81.61 | element 2 |
| 4 | 395.623 | 23.311 | air |  |
| 5 | 125.561 | 2.54 | 1.6968 / 55.46 | element 3 |
| 6 | 45.8 | 19 | 1.497 / 81.61 | element 4 |
| 7 | infinity | 3.5 | air |  |
| 8 | -182.993 | 3 | 1.83481 / 42.72 | element 5 |
| 9 | 130.744 | 3.918 | air |  |
| 10 | 120.895 | 5 | 1.72825 / 28.32 | element 6 |
| 11 | 180.606 | 1 | air |  |
| 12 | 180.606 | 11 | 1.497 / 81.61 | element 7 |
| 13 | -132.794 | 11.75014 | air |  |
| 14 | infinity | 2.4 | 1.48749 / 70.44 | element 8 |
| 15 | 88.416 | 76.424019 | air |  |
| 16 | infinity | 2 | air | stop |
| 17 | 106.016 | 6 | 1.70154 / 41.15 | element 9 |
| 18 | -55.84 | 1.5 | 1.76182 / 26.61 | element 10 |
| 19 | -711.3 | 3.306 | air |  |
| 20 | 121.063 | 4 | 1.84666 / 23.78 | element 11 |
| 21 | -70.819 | 1 | 1.6779 / 55.52 | element 12 |
| 22 | 31.549 | 4.5 | air |  |
| 23 | -53.211 | 1 | 1.6968 / 55.46 | element 13 |
| 24 | 185.513 | 9.236 | air |  |
| 25 | 66.705 | 7 | 1.58144 / 40.89 | element 14 |
| 26 | -66.705 | 3.504 | air |  |
| 27 | 125.27 | 9.5 | 1.58144 / 40.89 | element 15 |
| 28 | -38.741 | 1.5 | 1.84666 / 23.78 | element 16 |
| 29 | -400 | 72.910797 | air |  |
| 30 | infinity | 2 | 1.5168 / 64.2 |  |
| 31 | infinity | 0.976265 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 391.975776 | mm | 1.57 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
