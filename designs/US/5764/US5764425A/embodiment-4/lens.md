# Telephoto lens, 3 elements, 100 mm, f/4.6

- lens: US5764425A/embodiment-4
- source: US5764425A
- example: Embodiment 4, in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.6
- half_field_deg: 10.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Telephoto lens". It has 3 elements with
spherical surfaces only. The focal length is 100 mm at f/4.6, with a half field of 10.1 degrees.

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
| 1 | 26.9147 | 5.1667 | 1.58913 / 61.09 | element 1 |
| 2 | -78.9097 | 1.1667 | 1.80384 / 33.89 | element 2 |
| 3 | 129.186 | 16.6667 | air |  |
| 4 | infinity | 12.5 | air | stop |
| 5 | infinity | 10 | air |  |
| 6 | -10.8276 | 5.6667 | 1.58913 / 61.09 | element 3 |
| 7 | -14.0181 | 40.657 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 40.657 | mm | 0.163 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
