# Endoscope objective, 7 elements, 0.96 mm, f/5.63

- lens: US6582362B2/embodiment-2
- source: US6582362B2
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.96
- f_number: 5.63
- half_field_deg: 72.9
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Endoscope system". It has 7
elements with spherical surfaces only. The focal length is 0.96 mm at f/5.63, with a half field of
72.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 12 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 72.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2854 | 1.883 / 40.78 | element 1 |
| 2 | 0.6261 | 0.3777 | air |  |
| 3 | infinity | 0.1924 | 1.51399 / 75 |  |
| 4 | infinity | 0.0103 | air |  |
| 5 | 3.6661 | 1.3155 | 1.7725 / 49.6 | element 2 |
| 6 | -1.2411 | 0.0621 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | infinity | 0.0944 | 1.74 / 28.28 |  |
| 9 | infinity | 0.0312 | 1.524 / 30.2 | element 3 |
| 10 | -5.3843 | 0.2361 | 1.56384 / 60.67 | element 4 |
| 11 | 5.3843 | 0.0312 | 1.524 / 30.2 | element 5 |
| 12 | infinity | 0.0944 | 1.74 / 28.28 |  |
| 13 | infinity | 0.0504 | air |  |
| 14 | infinity | 0.1924 | 1.51399 / 75 |  |
| 15 | infinity | 0.049 | air |  |
| 16 | 3.5817 | 0.8067 | 1.6968 / 55.53 | element 6 |
| 17 | -0.7899 | 0.1737 | 1.84666 / 23.78 | element 7 |
| 18 | -3.1151 | 0.8206 | air |  |
| 19 | infinity | 0.6205 | 1.51633 / 64.15 |  |
| 20 | infinity | 0.7757 | 1.52287 / 59.89 |  |
| 21 | infinity | -0.073399 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.96 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
