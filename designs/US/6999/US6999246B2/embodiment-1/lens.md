# Laser scanning lens, 5 elements, 100 mm, f/6

- lens: US6999246B2/embodiment-1
- source: US6999246B2
- example: Embodiment 1, in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 6
- half_field_deg: 24.05
- wavelength_um: 0.5876
- reading: program

## Description

A laser scanning lens by Fujinon Corporation from the patent "Image scanning lens and image scanning
device that uses same". It has 5 elements with spherical surfaces only. The focal length is 100 mm
at f/6, with a half field of 24.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.05 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.84 | 1.97 | 1.65412 / 39.7 | element 1 |
| 2 | 15.45 | 0.45 | air |  |
| 3 | 15.74 | 9.47 | 1.618 / 63.4 | element 2 |
| 4 | 31.96 | 6.46 | air |  |
| 5 | infinity | 4.4 | air | stop |
| 6 | -53.28 | 2.15 | 1.56384 / 60.7 | element 3 |
| 7 | 31.76 | 10.34 | 1.713 / 53.9 | element 4 |
| 8 | -24.26 | 1.49 | air |  |
| 9 | -19.41 | 1.92 | 1.58144 / 40.7 | element 5 |
| 10 | -55.73 | 73.081708 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
