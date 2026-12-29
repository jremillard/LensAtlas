# Camera lens, 11 elements, 100 mm, f/2

- lens: US4382662A/embodiment-5
- source: US4382662A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Co., Ltd. from the patent "Inverted telephoto type wide angle lens
system". It has 11 elements with spherical surfaces only. The focal length is 100 mm at f/2, with a
half field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 5.25 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 386.19 | 13.01 | 1.6935 / 53.4 | element 1 |
| 2 | 1459.88 | 0.4 | air |  |
| 3 | 112.05 | 7.91 | 1.5182 / 59 | element 2 |
| 4 | 51.65 | 25.77 | air |  |
| 5 | 119.59 | 6.83 | 1.5168 / 64.1 | element 3 |
| 6 | 55.44 | 18.44 | air |  |
| 7 | 496.55 | 48.7 | 1.8052 / 25.4 | element 4 |
| 8 | -673.5 | 10.5 | air |  |
| 9 | 380.44 | 9 | 1.8074 / 31.6 | element 5 |
| 10 | 784.82 | 11.46 | air |  |
| 11 | 206.07 | 19.1 | 1.7856 / 42.8 | element 6 |
| 12 | -124.13 | 1 | air |  |
| 13 | -185.94 | 8.11 | 1.8052 / 25.4 | element 7 |
| 14 | 130.51 | 9.92 | air |  |
| 15 | -224.87 | 8.6 | 1.6968 / 55.5 | element 8 |
| 16 | -110.37 | 0.4 | air |  |
| 17 | -380.62 | 4.5 | 1.8052 / 25.4 | element 9 |
| 18 | 3855.2 | 12.44 | 1.7725 / 49.8 | element 10 |
| 19 | -148.84 | 0.4 | air |  |
| 20 | 2078.92 | 9.7 | 1.6968 / 55.5 | element 11 |
| 21 | -300.36 | 151.228662 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- For focusing, d10 = 10.61 and d11 = 1.85 at a magnification of 0.025, d10 = 6.20 and d11 = 6.26 at
  0.157 (in the table of the patent these are the spaces around the biconvex lens).
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the surfaces r8 and r9. The middle of the space is taken.
