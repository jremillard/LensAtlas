# Endoscope objective, 6 elements, 1 mm, f/2.86

- lens: US4877314A/embodiment-1
- source: US4877314A
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.86
- half_field_deg: 4.83
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/2.86,
with a half field of 4.83 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 6.0111 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.831 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.5396 | 0.1202 | 1.883 / 40.78 | element 1 |
| 2 | infinity | 0.018 | air |  |
| 3 | infinity | 0.6612 | 1.883 / 40.78 |  |
| 4 | infinity | 0.012 | air | stop |
| 5 | -0.1981 | 0.0361 | 1.72916 / 54.68 | element 2 |
| 6 | 0.4501 | 0.0216 | air |  |
| 7 | infinity | 0.0601 | 1.883 / 40.78 |  |
| 8 | infinity | 0.0422 | air |  |
| 9 | infinity | 0.107 | 1.72916 / 54.68 | element 3 |
| 10 | -0.2371 | 0.0505 | 1.84666 / 23.78 | element 4 |
| 11 | -0.342 | 0.0156 | air |  |
| 12 | 0.3881 | 0.1286 | 1.618 / 63.38 | element 5 |
| 13 | -0.2807 | 0.0361 | 1.78472 / 25.71 | element 6 |
| 14 | -1.0095 | 0.1982 | air |  |
| 15 | infinity | 0.0842 | 1.51633 / 64.15 |  |
| 16 | infinity | 0.003852 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| ih | image height of the chief ray, magnitude | 4.831 deg | 0.0908 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object: the patent prints S, the object distance, with a minus sign. The image of that object
  falls on the last surface.
