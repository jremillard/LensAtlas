# Laser scanning lens, 5 elements, 100 mm, f/6

- lens: US6999246B2/embodiment-1-lens-table-3
- source: US6999246B2
- example: Embodiment 1 lens table 3, in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 6
- half_field_deg: 24.1
- wavelength_um: 0.5876
- reading: program

## Description

A laser scanning lens by Fujinon Corporation from the patent "Image scanning lens and image scanning
device that uses same". It has 5 elements with spherical surfaces only. The focal length is 100 mm
at f/6, with a half field of 24.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.93 | 1.92 | 1.6134 / 44.3 | element 1 |
| 2 | 14.65 | 0.63 | air |  |
| 3 | 14.8 | 11.27 | 1.48749 / 70.2 | element 2 |
| 4 | 30.45 | 5.41 | air |  |
| 5 | infinity | 2.1 | air | stop |
| 6 | -50.54 | 1.59 | 1.51742 / 52.4 | element 3 |
| 7 | 30.89 | 12.74 | 1.713 / 53.9 | element 4 |
| 8 | -23.47 | 1.4 | air |  |
| 9 | -18.83 | 1.84 | 1.54814 / 45.8 | element 5 |
| 10 | -67.67 | 74.883982 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
