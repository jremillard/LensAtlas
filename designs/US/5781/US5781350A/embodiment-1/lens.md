# Endoscope objective, 5 elements, 1.69 mm, f/5.6

- lens: US5781350A/embodiment-1
- source: US5781350A
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.69
- f_number: 5.6
- half_field_deg: 54.7
- magnification: -0.143
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Objective lens for
endoscope". It has 5 elements with spherical surfaces only. The focal length is 1.69 mm at f/5.6,
with a half field of 54.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 11.9814 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.72 | 1.883 / 40.8 | element 1 |
| 2 | 1.004 | 0.05 | air |  |
| 3 | infinity | 0.02 | air | stop in the patent, stop |
| 4 | 5.325 | 1.43 | 1.7865 / 50 | 3 in the patent, element 2 |
| 5 | -1.061 | 0.06 | air | 4 in the patent |
| 6 | 19.642 | 1.21 | 1.6516 / 58.5 | 5 in the patent, element 3 |
| 7 | -1.073 | 0.3 | 1.84666 / 23.9 | 6 in the patent, element 4 |
| 8 | -2.355 | 0.05 | air | 7 in the patent |
| 9 | 3.462 | 0.3 | 1.61293 / 37 | 8 in the patent, element 5 |
| 10 | 1.657 | 0.87 | air | 9 in the patent |
| 11 | infinity | 0.5 | 1.524 / 69 | 10 in the patent |
| 12 | infinity | 1 | 1.53996 / 59.5 | 11 in the patent |
| 13 | infinity | -0.007186 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.69 | mm | 0.00676 | printed | lens table of Embodiment 1 in text.md |
| ih | image height of the chief ray, magnitude | 54.7 deg | 1.7 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification, -0.143, and no object distance. The object distance was
  calculated from it.
