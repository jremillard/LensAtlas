# Zoom lens, 13 elements, 38.799 to 146.853 mm, f/3.9 to 9.7

- lens: US5666229A/embodiment-30
- source: US5666229A
- example: Embodiment 30, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.799 to 146.853
- f_number: 3.9 to 9.7
- half_field_deg: 30.2 to 8.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 13
elements with spherical surfaces only. The focal length is 38.799 to 146.853 mm at f/3.9 to 9.7,
with a half field of 30.2 to 8.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d14 | d18 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.799 | 3.9 | 30.2 | 2.2273 | 9.7152 | 3.7674 | 7.6555 | 14.7962 |
| 2 | 75.328 | 6.1 | 15.5 | 7.61 | 4.4285 | 7.3613 | 4.0613 | 33.81978 |
| 3 | 146.8528 | 9.7 | 8.2 | 14.7855 | 1.2558 | 10.3543 | 1.0687 | 66.78046 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.2315 | 1.38 | 1.86074 / 23.01 | element 1 |
| 2 | 43.7628 | 4.4 | 1.5186 / 69.98 | element 2 |
| 3 | -53.8968 | d3 | air |  |
| 4 | -40.1762 | 1.26 | 1.74809 / 52.3 | element 3 |
| 5 | 20.8189 | 0.88 | air |  |
| 6 | 21.3856 | 2.76 | 1.80458 / 25.5 | element 4 |
| 7 | 1851.4159 | 1.6 | air |  |
| 8 | -21.7157 | 1.26 | 1.79668 / 45.37 | element 5 |
| 9 | -52.5487 | d9 | air |  |
| 10 | 27.3726 | 1.88 | 1.62041 / 60.14 | element 6 |
| 11 | -52.4243 | 0.13 | air |  |
| 12 | 30.8175 | 2.51 | 1.56384 / 60.69 | element 7 |
| 13 | -30.7809 | 1.26 | 1.79631 / 40.9 | element 8 |
| 14 | 125.5814 | d14 | air |  |
| 15 | infinity | 1.88 | air | stop |
| 16 | 38.5145 | 2.51 | 1.51835 / 60.23 | element 9 |
| 17 | -15.3596 | 1.26 | 1.80518 / 25.35 | element 10 |
| 18 | -40.1933 | d18 | air |  |
| 19 | 109.9525 | 2.89 | 1.78472 / 25.8 | element 11 |
| 20 | -24.7439 | 1.26 | 1.79668 / 45.37 | element 12 |
| 21 | 617.7218 | 4.63 | air |  |
| 22 | -12.9093 | 1.51 | 1.79668 / 45.37 | element 13 |
| 23 | -57.6176 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.799 | mm | 0.155 | printed | lens table of Embodiment 30 in text.md |
| f_2 | focal length | position 2 | 75.328 | mm | 0.301 | printed | lens table of Embodiment 30 in text.md |
| f_3 | focal length | position 3 | 146.8528 | mm | 0.587 | printed | lens table of Embodiment 30 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.8873 | mm | 0.0595 | printed | lens table of Embodiment 30 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 34.1176 | mm | 0.136 | printed | lens table of Embodiment 30 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 67.8124 | mm | 0.271 | printed | lens table of Embodiment 30 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 14.7962). The
  patent means something else, or the number was misread.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 74.9273), `f_3`
  (calculated 145.167), `bf_1` (calculated 14.7962), `bf_2` (calculated 33.8198), `bf_3` (calculated
  66.7805). The other printed values fit.
