# Endoscope objective, 7 elements, 3.812 mm, f/5

- lens: US4976524A/embodiment-1
- source: US4976524A
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.812
- f_number: 5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes
to be used for observing the interior of pipes". It has 7 elements with spherical surfaces only. The
focal length is 3.812 mm at f/5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.001 | 0.7 | 1.883 / 40.78 | element 1 |
| 2 | 2.166 | 3.36 | air |  |
| 3 | -14.805 | 3 | 1.697 / 48.51 | element 2 |
| 4 | 5.405 | 3 | 1.6727 / 32.1 | element 3 |
| 5 | -5.405 | 0 | air |  |
| 6 | infinity | 0.93 | air | stop |
| 7 | infinity | 0.5 | 1.51633 / 64.15 |  |
| 8 | infinity | 1.2 | air |  |
| 9 | 15.344 | 1.4 | 1.53256 / 45.91 | element 4 |
| 10 | -3.59 | 0.5 | 1.84666 / 23.78 | element 5 |
| 11 | -6.018 | 0.1 | air |  |
| 12 | 7.054 | 1.58 | 1.72916 / 54.68 | element 6 |
| 13 | -7.054 | 0.5 | 1.72825 / 28.46 | element 7 |
| 14 | 4.863 | 1.48 | air |  |
| 15 | infinity | 2.57 | 1.54869 / 45.55 |  |
| 16 | infinity | 1.5 | 1.51633 / 64.15 |  |
| 17 | infinity | 7.718 | 1.695 / 42.16 |  |
| 18 | infinity | -0.271663 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.812 | mm | 0.0152 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent also has a conical mirror, its surface 1, 4.1 mm in front of the lens. It is left out
  here, because the printed focal length is the one of the lens without it. So surface 1 here is
  surface 2 of the patent.
