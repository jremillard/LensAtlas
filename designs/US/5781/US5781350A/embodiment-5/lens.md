# Endoscope objective, 5 elements, 1.63 mm, f/5.6

- lens: US5781350A/embodiment-5
- source: US5781350A
- example: Embodiment 5, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.63
- f_number: 5.6
- half_field_deg: 53.3
- magnification: -0.134
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Objective lens for
endoscope". It has 5 elements with spherical surfaces only. The focal length is 1.63 mm at f/5.6,
with a half field of 53.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 12.0253 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 53.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.52 | 1.883 / 40.8 | element 1 |
| 2 | 1.066 | 0.1 | air |  |
| 3 | infinity | 0.02 | air | stop in the patent, stop |
| 4 | 7.378 | 1.06 | 1.7725 / 49.6 | 3 in the patent, element 2 |
| 5 | -1.05 | 0.05 | air | 4 in the patent |
| 6 | 16.536 | 0.3 | 1.80518 / 25.4 | 5 in the patent, element 3 |
| 7 | 1.567 | 0.83 | 1.72916 / 54.7 | 6 in the patent, element 4 |
| 8 | -2.531 | 0.05 | air | 7 in the patent |
| 9 | 2.348 | 0.37 | 1.7552 / 27.5 | 8 in the patent, element 5 |
| 10 | 1.333 | 0.78 | air | 9 in the patent |
| 11 | infinity | 0.5 | 1.524 / 69 | 10 in the patent |
| 12 | infinity | 1 | 1.53996 / 59.5 | 11 in the patent |
| 13 | infinity | 0.003961 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.63 | mm | 0.00652 | printed | lens table of Embodiment 5 in text.md |
| ih | image height of the chief ray, magnitude | 53.3 deg | 1.7 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification, -0.134, and no object distance. The object distance was
  calculated from it.
