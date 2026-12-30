# Zoom lens, 10 elements, 38.786 to 110.514 mm, f/4.1 to 8.2

- lens: US5666229A/embodiment-14
- source: US5666229A
- example: Embodiment 14, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 38.786 to 110.514
- f_number: 4.1 to 8.2
- half_field_deg: 29.2 to 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 10
elements with spherical surfaces only. The focal length is 38.786 to 110.514 mm at f/4.1 to 8.2,
with a half field of 29.2 to 10.8 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d6 | d8 | d12 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.7864 | 4.1 | 29.2 | 2.0721 | 4.0186 | 2.2605 | 16.1372 | 9.759373 |
| 2 | 110.514 | 8.2 | 10.8 | 16.9535 | 1.507 | 4.7721 | 1.2558 | 53.832449 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.0891 | 3.893 | 1.5186 / 69.98 | element 1 |
| 2 | -41.1675 | 1.381 | 1.86074 / 23.01 | element 2 |
| 3 | -70.7892 | d3 | air |  |
| 4 | -19.0835 | 1.356 | 1.79668 / 45.37 | element 3 |
| 5 | 19.5061 | 1.758 | 1.86074 / 23.01 | element 4 |
| 6 | 252.3507 | d6 | air |  |
| 7 | -70.8049 | 1.884 | 1.5186 / 69.98 | element 5 |
| 8 | -19.5338 | d8 | air |  |
| 9 | infinity | 1.884 | air | stop |
| 10 | 40.7059 | 3.014 | 1.62041 / 60.14 | element 6 |
| 11 | -11.9437 | 1.256 | 1.80518 / 25.35 | element 7 |
| 12 | -24.3877 | d12 | air |  |
| 13 | -80.4516 | 2.888 | 1.80518 / 25.35 | element 8 |
| 14 | -24.1593 | 0.628 | air |  |
| 15 | -59.6153 | 1.381 | 1.84042 / 43.35 | element 9 |
| 16 | -680.8291 | 4.395 | air |  |
| 17 | -15.8286 | 1.507 | 1.77279 / 49.45 | element 10 |
| 18 | -806.1242 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.7864 | mm | 0.155 | printed | lens table of Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 110.514 | mm | 0.442 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the index of surface 11 is printed as 2.80518 and taken as 1.80518. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  and the sharpest picture.
