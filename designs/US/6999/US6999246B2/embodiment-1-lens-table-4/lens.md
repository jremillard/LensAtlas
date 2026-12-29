# Laser scanning lens, 5 elements, 100 mm, f/6

- lens: US6999246B2/embodiment-1-lens-table-4
- source: US6999246B2
- example: Embodiment 1 lens table 4, in text.md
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
| 1 | 26.73 | 1.92 | 1.65412 / 39.7 | element 1 |
| 2 | 16.21 | 0.69 | air |  |
| 3 | 16.62 | 12.04 | 1.62041 / 60.3 | element 2 |
| 4 | 29.98 | 4.47 | air |  |
| 5 | infinity | 4.11 | air | stop |
| 6 | -51.56 | 1.69 | 1.51742 / 52.4 | element 3 |
| 7 | 32.18 | 10.78 | 1.6968 / 55.5 | element 4 |
| 8 | -21.81 | 1.02 | air |  |
| 9 | -18.82 | 1.94 | 1.66672 / 48.3 | element 5 |
| 10 | -48.58 | 74.420754 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
