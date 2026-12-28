# Telephoto lens, 16 elements, 392.075 mm, f/4.02

- lens: US9042038B2/embodiment-4
- source: US9042038B2
- example: Embodiment 4, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392.075
- f_number: 4.02
- half_field_deg: 1.58
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electronics Co., Ltd. from the patent "Telephoto lens system and
electronic apparatus having the same". It has 16 elements with spherical surfaces only. The focal
length is 392.075 mm at f/4.02, with a half field of 1.58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.5795 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 460 | 10 | 1.48749 / 70.44 | element 1 |
| 2 | -460 | 0.2 | air |  |
| 3 | 91.112 | 16 | 1.497 / 81.61 | element 2 |
| 4 | 400 | 24.205 | air |  |
| 5 | 125.561 | 2.54 | 1.6968 / 55.46 | element 3 |
| 6 | 45.8 | 19 | 1.497 / 81.61 | element 4 |
| 7 | infinity | 3.1 | air |  |
| 8 | -181.352 | 3 | 1.83481 / 42.72 | element 5 |
| 9 | 131.177 | 3.856 | air |  |
| 10 | 121.917 | 5 | 1.72825 / 28.32 | element 6 |
| 11 | 181.352 | 1 | air |  |
| 12 | 181.352 | 11 | 1.497 / 81.61 | element 7 |
| 13 | -131.177 | 11.680434 | air |  |
| 14 | infinity | 2.4 | 1.48749 / 70.44 | element 8 |
| 15 | 91.112 | 74.620935 | air |  |
| 16 | infinity | 3 | air | stop |
| 17 | 121.917 | 6 | 1.72342 / 37.99 | element 9 |
| 18 | -52.37 | 1.5 | 1.76182 / 26.61 | element 10 |
| 19 | -692.229 | 4.78 | air |  |
| 20 | 125.561 | 4 | 1.84666 / 23.78 | element 11 |
| 21 | -66.522 | 1 | 1.6968 / 55.46 | element 12 |
| 22 | 31.206 | 4.5 | air |  |
| 23 | -52.37 | 1 | 1.6968 / 55.46 | element 13 |
| 24 | 205.584 | 8.793 | air |  |
| 25 | 66.522 | 7 | 1.54814 / 45.82 | element 14 |
| 26 | -66.522 | 3.809 | air |  |
| 27 | 96.042 | 9.5 | 1.58144 / 40.89 | element 15 |
| 28 | -41.103 | 1.5 | 1.84666 / 23.78 | element 16 |
| 29 | -400 | 70.516 | air |  |
| 30 | infinity | 2 | 1.5168 / 64.2 |  |
| 31 | infinity | 0.973641 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.074543 | mm | 1.57 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
