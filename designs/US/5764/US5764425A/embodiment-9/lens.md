# Telephoto lens, 3 elements, 100 mm, f/4.64

- lens: US5764425A/embodiment-9
- source: US5764425A
- example: Embodiment 9, in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.64
- half_field_deg: 10.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Telephoto lens". It has 3 elements with
spherical surfaces only. The focal length is 100 mm at f/4.64, with a half field of 10.1 degrees.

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
| 1 | 24.4495 | 5.3333 | 1.53172 / 48.97 | element 1 |
| 2 | -79.7678 | 1.1667 | 1.80518 / 25.35 | element 2 |
| 3 | 162.9677 | 16.6667 | air |  |
| 4 | infinity | 12.5 | air | stop |
| 5 | infinity | 6.5833 | air |  |
| 6 | -10.7757 | 6 | 1.56384 / 60.69 | element 3 |
| 7 | -14.2219 | 43.736 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 9 in text.md |
| bf | paraxial focus from the last surface of the table |  | 43.736 | mm | 0.175 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
