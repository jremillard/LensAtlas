# Endoscope objective, 4 elements, 1.22 mm, f/8

- lens: US5579174A/embodiment-2
- source: US5579174A
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.22
- f_number: 8
- half_field_deg: 69
- magnification: -0.106
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Objective lens for
endoscope". It has 4 elements with spherical surfaces only. The focal length is 1.22 mm at f/8, with
a half field of 69 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 11.9876 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 69.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.51633 / 64.1 | element 1 |
| 2 | 0.559 | 0.09 | air |  |
| 3 | infinity | 0.03 | air | stop in the patent, stop |
| 4 | -43.066 | 0.5 | 1.72916 / 54.7 | 3 in the patent, element 2 |
| 5 | -0.509 | 0.07 | air | 4 in the patent |
| 6 | 4.609 | 0.26 | 1.80518 / 25.4 | 5 in the patent, element 3 |
| 7 | 0.768 | 0.42 | 1.58313 / 59.4 | 6 in the patent, element 4 |
| 8 | 4.212 | 0.54 | air | 7 in the patent |
| 9 | infinity | 0.6 | 1.53 / 50 | 8 in the patent |
| 10 | infinity | 0.4 | 1.54 / 40 | 9 in the patent |
| 11 | infinity | 0.007374 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.22 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.106, like the distance of the
  image.
