# Telephoto lens, 3 elements, 100 mm, f/4.63

- lens: US5764425A/embodiment-7
- source: US5764425A
- example: Embodiment 7, in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.63
- half_field_deg: 10.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Telephoto lens". It has 3 elements with
spherical surfaces only. The focal length is 100 mm at f/4.63, with a half field of 10.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.7942 | 5.3333 | 1.74443 / 49.52 | element 1 |
| 2 | -53.8486 | 1.1667 | 1.80384 / 33.89 | element 2 |
| 3 | 59.2046 | 16.6667 | air |  |
| 4 | infinity | 12.5 | air | stop |
| 5 | infinity | 9.75 | air |  |
| 6 | -10.0787 | 3.1667 | 1.6228 / 57.03 | element 3 |
| 7 | -11.879 | 44.216 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 44.216 | mm | 0.177 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
