# Zoom lens, 6 elements, 10 to 15.37 mm, f/3.45

- lens: US4874232A/embodiment-2
- source: US4874232A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 10 to 15.37
- f_number: 3.45
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Imaging optical system". It has 6 elements
with spherical surfaces only. The focal length is 10 to 15.37 mm at f/3.45. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of -274.876 from surface 1. It is a virtual one: the light runs towards it.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.2095.
- Image plane: the last thickness is the paraxial image of the object.

| position | focal length | F-number | half field (deg) | d7 | d9 | d13 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 10 | 3.449 | not given | 0.605 | 0.55 | 1.836 | 2.08409 |
| 2 | 12.3 | 3.449 | not given | 0.467 | 1.314 | 1.209 | 2.08405 |
| 3 | 15.37 | 3.449 | not given | 0.605 | 1.946 | 0.44 | 2.08214 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1649 | air | stop |
| 2 | infinity | 0.5498 | 1.51633 / 64.15 |  |
| 3 | infinity | 1.9241 | air |  |
| 4 | infinity | 0.5498 | 1.51633 / 64.15 |  |
| 5 | infinity | 1.7592 | air |  |
| 6 | infinity | 4.9478 | 1.79952 / 42.24 |  |
| 7 | infinity | d7 | air |  |
| 8 | 4.9648 | 1.6877 | 1.51633 / 64.15 | element 1 |
| 9 | 13.928 | d9 | air |  |
| 10 | infinity | 4.1012 | 1.54869 / 45.55 |  |
| 11 | infinity | 0.6597 | air |  |
| 12 | -4.7383 | 0.4398 | 1.883 / 40.78 | element 2 |
| 13 | 9.337 | d13 | air |  |
| 14 | infinity | 1.7097 | 1.72916 / 54.68 | element 3 |
| 15 | -10.2677 | 0.11 | air |  |
| 16 | 20.7735 | 1.3744 | 1.72916 / 54.68 | element 4 |
| 17 | -12.0027 | 0.11 | air |  |
| 18 | 6.5805 | 1.6218 | 1.72916 / 54.68 | element 5 |
| 19 | -71.5316 | 0.5333 | 1.84666 / 23.78 | element 6 |
| 20 | 12.2617 | 1.028 | air |  |
| 21 | infinity | 5.7724 | 1.54869 / 45.55 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 12.3 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 15.37 | mm | 0.0615 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens stands behind the eyepiece of an endoscope. The table prints the object point 274.876.
  Taken as a point behind the stop, towards which the light runs, the image stays at the same place
  in all three positions to 0.002 mm; with an object in front or at infinity it would move by 0.5 mm
  or more.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
