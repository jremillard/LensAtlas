# Zoom lens, 13 elements, 38.8 mm, f/3.9

- lens: US5666229A/embodiment-30
- source: US5666229A
- example: Embodiment 30, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 38.8
- f_number: 3.9
- half_field_deg: 30.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 13
elements with spherical surfaces only. The focal length is 38.8 mm at f/3.9, with a half field of
30.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.2315 | 1.38 | 1.86074 / 23.01 | element 1 |
| 2 | 43.7628 | 4.4 | 1.5186 / 69.98 | element 2 |
| 3 | -53.8968 | 2.2273 | air |  |
| 4 | -40.1762 | 1.26 | 1.74809 / 52.3 | element 3 |
| 5 | 20.8189 | 0.88 | air |  |
| 6 | 21.3856 | 2.76 | 1.80458 / 25.5 | element 4 |
| 7 | 1851.4159 | 1.6 | air |  |
| 8 | -21.7157 | 1.26 | 1.79668 / 45.37 | element 5 |
| 9 | -52.5487 | 9.7152 | air |  |
| 10 | 27.3726 | 1.88 | 1.62041 / 60.14 | element 6 |
| 11 | -52.4243 | 0.13 | air |  |
| 12 | 30.8175 | 2.51 | 1.56384 / 60.69 | element 7 |
| 13 | -30.7809 | 1.26 | 1.79631 / 40.9 | element 8 |
| 14 | 125.5814 | 3.7674 | air |  |
| 15 | infinity | 1.88 | air | stop |
| 16 | 38.5145 | 2.51 | 1.51835 / 60.23 | element 9 |
| 17 | -15.3596 | 1.26 | 1.80518 / 25.35 | element 10 |
| 18 | -40.1933 | 7.6555 | air |  |
| 19 | 109.9525 | 2.89 | 1.78472 / 25.8 | element 11 |
| 20 | -24.7439 | 1.26 | 1.79668 / 45.37 | element 12 |
| 21 | 617.7218 | 4.63 | air |  |
| 22 | -12.9093 | 1.51 | 1.79668 / 45.37 | element 13 |
| 23 | -57.6176 | 14.796195 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 38.8 | mm | 0.155 | printed | lens table of Embodiment 30 in text.md |
| bf | paraxial focus from the last surface of the table |  | 14.8873 | mm | 0.0595 | printed | lens table of Embodiment 30 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 14.7962). The
  patent means something else, or the number was misread.
- The space after surface 3, 9, 14, 18 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
