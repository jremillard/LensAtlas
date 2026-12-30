# Endoscope objective, 7 elements, 1 mm, f/6.39

- lens: US5424877A/embodiment-29
- source: US5424877A
- example: Embodiment 29, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 6.39
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Observation optical system for
endoscopes". It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/6.39.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2128 | 1.7682 / 71.79 | element 1 |
| 2 | 7.7761 | 0.2043 | air |  |
| 3 | infinity | 0.1702 | 1.8044 / 39.58 | element 2 |
| 4 | 0.5628 | 0.2553 | air |  |
| 5 | infinity | 0.4043 | 1.788 / 47.43 |  |
| 6 | infinity | 0.0477 | air |  |
| 7 | infinity | 1.1018 | 1.788 / 47.43 |  |
| 8 | infinity | 2.5561 | 1.788 / 47.38 | element 3, stop |
| 9 | -1.9303 | 0.128 | air |  |
| 10 | 3.4711 | 1.1916 | 1.60311 / 60.7 | element 4 |
| 11 | -1.7822 | 0.4257 | 1.84666 / 23.78 | element 5 |
| 12 | -3.2985 | 0.9362 | air |  |
| 13 | -1.2017 | 1.2461 | 1.78472 / 25.71 | element 6 |
| 14 | infinity | 0.78 | 1.713 / 53.84 | element 7 |
| 15 | -2.0041 | 1.628032 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 29 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
