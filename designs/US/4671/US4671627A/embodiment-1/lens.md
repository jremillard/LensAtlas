# Copying lens, 8 elements, 40.08 mm, f/4

- lens: US4671627A/embodiment-1
- source: US4671627A
- example: Embodiment 1, in text.md
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 40.08
- f_number: 4
- half_field_deg: 20.7
- wavelength_um: 0.5876
- reading: program
- magnification: 0.112

## Description

A copying lens by Ricoh Company, Ltd. from the patent "Gaussian lens". It has 8 elements with
spherical surfaces only. The focal length is 40.08 mm at f/4, with a half field of 20.7 degrees, at
a magnification of 0.112.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 379.2494 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.95 | 1.5 | 1.6398 / 34.5 | element 1 |
| 2 | 13.702 | 5.6 | 1.755 / 52.3 | element 2 |
| 3 | 35.146 | 0.13 | air |  |
| 4 | 11.298 | 1.8 | 1.7725 / 49.6 | element 3 |
| 5 | 13.56 | 0.9 | 1.71736 / 29.5 | element 4 |
| 6 | 8.129 | 4.9 | air |  |
| 7 | infinity | 4.9 | air | stop |
| 8 | -10.382 | 0.9 | 1.6398 / 34.5 | element 5 |
| 9 | -17.918 | 1.6 | 1.755 / 52.3 | element 6 |
| 10 | -14.613 | 0.13 | air |  |
| 11 | -87.155 | 5 | 1.755 / 52.3 | element 7 |
| 12 | -13.56 | 1.5 | 1.6398 / 34.5 | element 8 |
| 13 | -21.095 | 23.757 | air |  |
| 14 | infinity | 0.7 | 1.51633 / 64.1 |  |
| 15 | infinity | 3.40503 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40.08 | mm | 0.16 | printed | lens table of Embodiment 1 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.112 |  | 0.00112 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object lies on a contact glass, 5.00 mm thick (index 1.51633, Abbe number 64.1), whose back
  surface is 375.952 in front of surface 1. The object distance given here is 375.952 + 5/1.51633,
  which gives the same paraxial image without the glass. Surfaces 14 and 15 are the cover glass.
- The focal length is printed for the e line, the indices for the d line.
