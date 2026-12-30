# Camera lens, 9 elements, 35 mm, f/1.5

- lens: US11899280B2/embodiment-1
- source: US11899280B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 1.5
- half_field_deg: 13.03
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Tamron Co., Ltd. from the patent "Optical system and imaging device". It has 9
elements with spherical surfaces only. The focal length is 35 mm at f/1.5, with a half field of
13.03 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.03 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.641 | 2.82 | 1.8081 / 22.76 | element 1 |
| 2 | 42.407 | 0.2 | air |  |
| 3 | 17.806 | 6.27 | 1.497 / 81.54 | element 2 |
| 4 | 1633.777 | 0.243 | air |  |
| 5 | 119.959 | 2 | 1.6134 / 44.27 | element 3 |
| 6 | 11.434 | 4.66 | air |  |
| 7 | infinity | 4.78 | air | stop |
| 8 | -13.365 | 1.5 | 1.8548 / 24.8 | element 4 |
| 9 | 58.53 | 6 | 1.497 / 81.54 | element 5 |
| 10 | -17.008 | 1.329 | air |  |
| 11 | 61.353 | 5.2 | 1.9053 / 35.04 | element 6 |
| 12 | -36.177 | 1.797 | air |  |
| 13 | 19.74 | 8.35 | 1.497 / 81.54 | element 7 |
| 14 | -16.759 | 2 | 1.5174 / 52.2 | element 8 |
| 15 | 14.063 | 3.396 | air |  |
| 16 | 47.525 | 5.88 | 1.762 / 40.1 | element 9 |
| 17 | -195.809 | 15.164 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the thickness of surface 16 is 5.88; the patent prints 5.33. US11994745B2
  prints the same lens with 5.88. The focal length is then 34.995 instead of 34.955 (35 is printed),
  and the light spot in the middle shrinks from 58 to 6 micrometers.
