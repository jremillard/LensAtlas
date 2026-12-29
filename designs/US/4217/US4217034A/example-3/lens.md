# Camera lens, 8 elements, 100 mm, f/2.5

- lens: US4217034A/example-3
- source: US4217034A
- example: Example 3, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.5
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Retrofocus type wide angle
photographic lens". It has 8 elements with spherical surfaces only. The focal length is 100 mm at
f/2.5, with a half field of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 6.51 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 316.47 | 11.04 | 1.65844 / 50.9 | element 1 |
| 2 | 1393.72 | 0.41 | air |  |
| 3 | 92.85 | 4.88 | 1.65844 / 50.9 | element 2 |
| 4 | 46.25 | 22.9 | air |  |
| 5 | 138.89 | 7.4 | 1.64 / 60.1 | element 3 |
| 6 | 47.03 | 14.92 | air |  |
| 7 | 121.6 | 35.15 | 1.80518 / 25.4 | element 4 |
| 8 | -336.11 | 13.02 | air |  |
| 9 | 650.28 | 16.78 | 1.64 / 60.1 | element 5 |
| 10 | -73.21 | 0.57 | air |  |
| 11 | -105.18 | 9.64 | 1.80518 / 25.4 | element 6 |
| 12 | 138.91 | 10.46 | air |  |
| 13 | -434.58 | 14.61 | 1.64 / 60.1 | element 7 |
| 14 | -80.36 | 0.41 | air |  |
| 15 | -640.54 | 14.12 | 1.64 / 60.1 | element 8 |
| 16 | -115.37 | 162.762913 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 162.789 | mm | 0.651 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the fourth and the fifth lens. The middle of the space is
  taken.
