# Zoom lens, 11 elements, 1 to 2.02 mm, f/2.05 to 2.83

- lens: US5353157A/example-1
- source: US5353157A
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 2.02
- f_number: 2.05 to 2.83
- half_field_deg: 23.95 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focusing zoom lens". It has 11 elements
with spherical surfaces only. The focal length is 1 to 2.02 mm at f/2.05 to 2.83, with a half field
of 23.95 to 3.3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.05 | 23.95 | 0.2 | 2.93 | 1.34 | 1.208614 |
| 2 | 2.02 | 2.83 | 3.3 | 1.24 | 1.89 | 1.04 | 1.512269 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.8663 | 0.1667 | 1.80518 / 25.4 | element 1 |
| 2 | 3.3829 | 0.7222 | 1.51633 / 64.1 | element 2 |
| 3 | -8.0915 | 0.0278 | air |  |
| 4 | 2.5531 | 0.4028 | 1.60311 / 60.7 | element 3 |
| 5 | 6.2798 | d5 | air |  |
| 6 | 16.673 | 0.1111 | 1.6968 / 55.5 | element 4 |
| 7 | 1.0768 | 0.4891 | air |  |
| 8 | -1.5016 | 0.0972 | 1.6968 / 55.5 | element 5 |
| 9 | 1.5016 | 0.375 | 1.84666 / 23.9 | element 6 |
| 10 | -14.9686 | d10 | air |  |
| 11 | infinity | 0.2778 | air | stop |
| 12 | 2.7842 | 0.3333 | 1.63854 / 55.4 | element 7 |
| 13 | -4.5959 | 0.0832 | air |  |
| 14 | -2.156 | 0.1111 | 1.80518 / 25.4 | element 8 |
| 15 | -3.2269 | d15 | air |  |
| 16 | 4.3594 | 0.1111 | 1.84666 / 23.9 | element 9 |
| 17 | 1.9151 | 0.0193 | air |  |
| 18 | 2.1825 | 0.3472 | 1.51633 / 64.1 | element 10 |
| 19 | -3.9148 | 0.0208 | air |  |
| 20 | 2.7545 | 0.2778 | 1.51633 / 64.1 | element 11 |
| 21 | -219.0174 | 0.6944 | air |  |
| 22 | infinity | 0.8333 | 1.51633 / 64.1 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 2.02 | mm | 0.00808 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
