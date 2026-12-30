# Camera lens, 11 elements, 300 mm, f/2

- lens: US4732459A/embodiment-2
- source: US4732459A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Fast telephoto lens". It has 11 elements with
spherical surfaces only. The focal length is 300 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 396.963 | 15 | 1.62041 / 60.3 | element 1 |
| 2 | -856.209 | 0.4 | air |  |
| 3 | 169.663 | 25 | 1.49782 / 82.3 | element 2 |
| 4 | -848.7 | 2.35 | air |  |
| 5 | -708 | 5 | 1.75692 / 31.7 | element 3 |
| 6 | 295.194 | 1.4 | air |  |
| 7 | 171.269 | 16 | 1.49782 / 82.3 | element 4 |
| 8 | 686.191 | 78.913 | air |  |
| 9 | 1756.745 | 10 | 1.79504 / 28.6 | element 5 |
| 10 | -140.24 | 3 | 1.51454 / 54.6 | element 6 |
| 11 | 138.77 | 9.626 | air |  |
| 12 | -165.595 | 3.95 | 1.58913 / 61.2 | element 7 |
| 13 | 87.786 | 23.602 | air |  |
| 14 | 628.332 | 1.5 | 1.68893 / 31.1 | element 8 |
| 15 | 130 | 7 | 1.6935 / 53.8 | element 9 |
| 16 | -727.144 | 2 | air |  |
| 17 | 254.899 | 2.35 | 1.69895 / 30.1 | element 10 |
| 18 | 127 | 8.5 | 1.6968 / 55.6 | element 11 |
| 19 | -169.604 | 110.036812 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 110.073 | mm | 0.44 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
