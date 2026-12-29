# Endoscope objective, 7 elements, 1.081 to 0.936 mm, f/3.51 to 3.33

- lens: US4877314A/embodiment-6
- source: US4877314A
- example: Embodiment 6, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 1.081 to 0.936
- f_number: 3.51 to 3.33
- half_field_deg: 4.44 to 4.81
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 7 elements with spherical surfaces only. The focal length is 1.081 to 0.936 mm
at f/3.51 to 3.33, with a half field of 4.44 to 4.81 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 1.081 | 3.506 | 4.442 | infinity | 0.1891 | 0.0408 | 0.00339 |
| 2 | 1 | 3.144 | 5.001 | 11.4969 | 0.1084 | 0.1215 | 0.003433 |
| 3 | 0.936 | 3.334 | 4.806 | 5.3054 | 0.0345 | 0.1954 | 0.003411 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4139 | 0.1966 | 1.51633 / 64.15 | element 1 |
| 2 | 3.4436 | 0.2345 | air |  |
| 3 | 0.1934 | 0.1449 | 1.51633 / 64.15 | element 2 |
| 4 | 0.1798 | 0.0115 | air |  |
| 5 | infinity | 0.0115 | air | stop |
| 6 | -0.1972 | 0.0345 | 1.58913 / 60.97 | element 3 |
| 7 | 0.2367 | 0.0207 | air |  |
| 8 | infinity | 0.0575 | 1.883 / 40.78 |  |
| 9 | infinity | d9 | air |  |
| 10 | infinity | 0.1023 | 1.72916 / 54.68 | element 4 |
| 11 | -0.2267 | 0.0483 | 1.84666 / 23.78 | element 5 |
| 12 | -0.3271 | 0.0149 | air |  |
| 13 | 0.3711 | 0.123 | 1.618 / 63.38 | element 6 |
| 14 | -0.2685 | 0.0345 | 1.78472 / 25.71 | element 7 |
| 15 | -0.9654 | d15 | air |  |
| 16 | infinity | 0.0805 | 1.51633 / 64.15 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.081 | mm | 0.00432 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 1 | mm | 0.5 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 0.936 | mm | 0.00374 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- An image height of 0.0868 at all three settings.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Positions 2 and 3 are the settings that the patent calls focusing A and B. S, printed with a minus
  sign, is the object distance.
