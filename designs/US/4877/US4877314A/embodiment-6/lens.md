# Endoscope objective, 7 elements, 1.081 mm, f/3.51

- lens: US4877314A/embodiment-6
- source: US4877314A
- example: Embodiment 6, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.081
- f_number: 3.51
- half_field_deg: 4.44
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 7 elements with spherical surfaces only. The focal length is 1.081 mm at f/3.51,
with a half field of 4.44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.442 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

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
| 9 | infinity | 0.1891 | air |  |
| 10 | infinity | 0.1023 | 1.72916 / 54.68 | element 4 |
| 11 | -0.2267 | 0.0483 | 1.84666 / 23.78 | element 5 |
| 12 | -0.3271 | 0.0149 | air |  |
| 13 | 0.3711 | 0.123 | 1.618 / 63.38 | element 6 |
| 14 | -0.2685 | 0.0345 | 1.78472 / 25.71 | element 7 |
| 15 | -0.9654 | 0.0408 | air |  |
| 16 | infinity | 0.0805 | 1.51633 / 64.15 |  |
| 17 | infinity | 0.00339 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.081 | mm | 0.006 | printed | lens table of Embodiment 6 in text.md |
| ih | image height of the chief ray, magnitude | 4.442 deg | 0.0868 | mm | 0.006 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
