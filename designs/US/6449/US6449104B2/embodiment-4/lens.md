# Telephoto lens, 6 elements, 26.62 mm, f/1.44

- lens: US6449104B2/embodiment-4
- source: US6449104B2
- example: Embodiment 4, in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.62
- f_number: 1.44
- half_field_deg: 1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Fuji Photo Optical Co., LTD from the patent "Gaussian lens". It has 6 elements
with spherical surfaces only. The focal length is 26.62 mm at f/1.44, with a half field of 1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.02 | 4.13 | 1.84614 / 43.4 | element 1 |
| 2 | -668.48 | 0.08 | air |  |
| 3 | 16.22 | 2.77 | 1.84662 / 43.3 | element 2 |
| 4 | 20.56 | 1.61 | air |  |
| 5 | -127.07 | 0.98 | 1.73308 / 28.3 | element 3 |
| 6 | 10.41 | 4.72 | air |  |
| 7 | infinity | 5.75 | air | stop |
| 8 | -25.76 | 1 | 1.74076 / 27.8 | element 4 |
| 9 | 13.11 | 5.76 | 1.72 / 42 | element 5 |
| 10 | -15.13 | 0.09 | air |  |
| 11 | 16.37 | 2.73 | 1.8348 / 42.7 | element 6 |
| 12 | 35.21 | 0 | air |  |
| 13 | infinity | 5 | 1.5168 / 64.2 |  |
| 14 | infinity | 11.14609 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.62 | mm | 0.106 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 11.15 | mm | 0.0446 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
