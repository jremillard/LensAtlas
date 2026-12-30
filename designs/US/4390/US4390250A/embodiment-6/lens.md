# Camera lens, 6 elements, 100 mm, f/2.8

- lens: US4390250A/embodiment-6
- source: US4390250A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 30
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3.285 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.066 | 8.48 | 1.757 / 47.87 | element 1 |
| 2 | 73.914 | 3.81 | air |  |
| 3 | -181.54 | 2.93 | 1.84666 / 23.9 | element 2 |
| 4 | 96.835 | 6.29 | air |  |
| 5 | 68.317 | 5.87 | 1.7432 / 49.31 | element 3 |
| 6 | -154.517 | 6.57 | air |  |
| 7 | 5221.1 | 5.87 | 1.84666 / 23.9 | element 4 |
| 8 | 1323.47 | 10.89 | air |  |
| 9 | -19.185 | 3.52 | 1.7495 / 35.27 | element 5 |
| 10 | -41.262 | 2.05 | air |  |
| 11 | -104.096 | 10.26 | 1.71736 / 29.51 | element 6 |
| 12 | -52.305 | 34.912879 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The F-number and the field are the one the patent names for the invention as a whole, not next to
  the table.
