# Endoscope objective, 6 elements, 1 mm, f/2.5

- lens: US4877314A/embodiment-4
- source: US4877314A
- example: Embodiment 4, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.5
- half_field_deg: 10.85
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/2.5, with
a half field of 10.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 4.3535 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.849 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9491 | 0.185 | 1.6968 / 55.52 | element 1 |
| 2 | infinity | 0.0435 | air |  |
| 3 | infinity | 0.6095 | 1.8061 / 40.95 |  |
| 4 | infinity | 0.0653 | air |  |
| 5 | -1.7941 | 0.1088 | 1.64769 / 33.8 | element 2 |
| 6 | 1.123 | 0.0435 | air |  |
| 7 | infinity | 0.1088 | 1.51633 / 64.15 | stop |
| 8 | infinity | 0.2177 | air |  |
| 9 | -3.2788 | 0.0871 | 1.78472 / 25.71 | element 3 |
| 10 | 1.0923 | 0.2177 | 1.6968 / 55.52 | element 4 |
| 11 | -0.6532 | 0.0435 | air |  |
| 12 | 0.7175 | 0.283 | 1.58913 / 60.97 | element 5 |
| 13 | -0.5087 | 0.0871 | 1.78472 / 25.71 | element 6 |
| 14 | -1.1008 | 0.2815 | air |  |
| 15 | infinity | 0.2177 | 1.62004 / 36.25 |  |
| 16 | infinity | 0.012448 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| ih | image height of the chief ray, magnitude | 10.849 deg | 0.185 | mm | 0.006 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object: the patent prints S, the object distance, with a minus sign. The image of that object
  falls on the last surface.
