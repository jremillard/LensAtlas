# Endoscope objective, 9 elements, 1 mm, f/2.67

- lens: US4877314A/embodiment-5
- source: US4877314A
- example: Embodiment 5, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.67
- half_field_deg: 6.55
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 9 elements with spherical surfaces only. The focal length is 1 mm at f/2.67,
with a half field of 6.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 6.2177 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.549 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1717 | 1.51633 / 64.15 | element 1 |
| 2 | -1.9275 | 0.0258 | air |  |
| 3 | 0.5198 | 0.2986 | 1.6516 / 58.52 | element 2 |
| 4 | -1.8294 | 0.0688 | 1.80518 / 25.43 | element 3 |
| 5 | 1.9696 | 0.2585 | air |  |
| 6 | -1.4308 | 0.0286 | 1.72916 / 54.68 | element 4 |
| 7 | 0.3148 | 0.0572 | air |  |
| 8 | infinity | 0.0057 | air | stop |
| 9 | -0.664 | 0.124 | 1.58913 / 60.97 | element 5 |
| 10 | -0.1236 | 0.1192 | 1.66998 / 39.32 | element 6 |
| 11 | -0.4342 | 0.1898 | air |  |
| 12 | 4.0835 | 0.1097 | 1.8061 / 40.95 | element 7 |
| 13 | -0.4992 | 0.0143 | air |  |
| 14 | 0.4058 | 0.1812 | 1.60311 / 60.7 | element 8 |
| 15 | -0.4058 | 0.0572 | 1.80518 / 25.43 | element 9 |
| 16 | 0.6743 | 0.2022 | air |  |
| 17 | infinity | 0.0668 | 1.56384 / 60.69 |  |
| 18 | infinity | -0.005509 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| ih | image height of the chief ray, magnitude | 6.549 deg | 0.124 | mm | 0.006 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object: the patent prints S, the object distance, with a minus sign. The image of that object
  falls on the last surface.
