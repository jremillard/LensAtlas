# Endoscope objective, 2 elements, 1 mm, f/5

- lens: US6134056A/embodiment-15
- source: US6134056A
- example: Embodiment 15, in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 5
- half_field_deg: 57
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 2 elements with spherical surfaces only. The focal length is 1 mm at f/5, with a
half field of 57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 14.982 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3329 | 1.7682 / 71.79 |  |
| 2 | infinity | 0.05 | air | stop |
| 3 | -1.322 | 0.7728 | 1.883 / 40.78 | element 1 |
| 4 | -0.8387 | 0.0832 | air |  |
| 5 | infinity | 0.8977 | 1.514 / 75 | element 2 |
| 6 | -1.2889 | 0.2 | air |  |
| 7 | infinity | 1.0395 | 1.51633 / 64.15 |  |
| 8 | infinity | 0.000014 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 15 in text.md |
| ih | image height of the chief ray, magnitude | 57.0 deg | 0.882 | mm | 0.0176 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
