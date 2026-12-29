# Copying lens, 8 elements, 40.1 mm, f/4

- lens: US4671627A/embodiment-2
- source: US4671627A
- example: Embodiment 2, in text.md
- type: copying lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 40.1
- f_number: 4
- half_field_deg: 20.7
- wavelength_um: 0.5876
- reading: program
- magnification: 0.112

## Description

A copying lens by Ricoh Company, Ltd. from the patent "Gaussian lens". It has 8 elements with
spherical surfaces only. The focal length is 40.1 mm at f/4, with a half field of 20.7 degrees, at a
magnification of 0.112.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 378.2154 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.5 | 5.9 | 1.755 / 52.3 | element 1 |
| 2 | 75 | 1.5 | 1.69895 / 30.1 | element 2 |
| 3 | 34.86 | 0.13 | air |  |
| 4 | 11.5 | 1.9 | 1.755 / 52.3 | element 3 |
| 5 | 14.098 | 0.9 | 1.68893 / 31.1 | element 4 |
| 6 | 8.201 | 4.98 | air |  |
| 7 | infinity | 4.98 | air | stop |
| 8 | -10.2 | 0.9 | 1.6727 / 32.1 | element 5 |
| 9 | -23 | 1.95 | 1.755 / 52.3 | element 6 |
| 10 | -14.364 | 0.13 | air |  |
| 11 | -86 | 1.5 | 1.64769 / 33.8 | element 7 |
| 12 | -500 | 4.5 | 1.755 / 52.3 | element 8 |
| 13 | -20.058 | 25.808 | air |  |
| 14 | infinity | 0.7 | 1.51633 / 64.1 |  |
| 15 | infinity | 1.12696 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40.1 | mm | 0.16 | printed | lens table of Embodiment 2 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.112 |  | 0.00112 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object lies on a contact glass, 5.00 mm thick (index 1.51633, Abbe number 64.1), whose back
  surface is 374.918 in front of surface 1. The object distance given here is 374.918 + 5/1.51633,
  which gives the same paraxial image without the glass. Surfaces 14 and 15 are the cover glass.
- The focal length is printed for the e line, the indices for the d line.
