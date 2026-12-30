# Telephoto lens, 6 elements, 105 mm, f/2

- lens: US4908639A/embodiment-1
- source: US4908639A
- example: Embodiment 1, in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 105
- f_number: 2
- half_field_deg: 11.5
- magnification: -0.0333
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system having a variable out-of-focus
state". It has 6 elements with spherical surfaces only. The focal length is 105 mm at f/2, with a
half field of 11.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 3189.39 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48 | 10 | 1.670249 / 57.53 | element 1 |
| 2 | 446.083 | 5 | air |  |
| 3 | 38.635 | 7.5 | 1.6935 / 53.72 | element 2 |
| 4 | 66.09 | 2.5 | air |  |
| 5 | 255.958 | 3 | 1.68893 / 31.08 | element 3 |
| 6 | 26.161 | 30 | air |  |
| 7 | -31.507 | 3 | 1.71736 / 29.46 | element 4 |
| 8 | -111.66 | 4 | air |  |
| 9 | -94.587 | 4.8 | 1.76684 / 46.8 | element 5 |
| 10 | -40.03 | 0.2 | air |  |
| 11 | 112.887 | 4.8 | 1.796681 / 45.37 | element 6 |
| 12 | -157.361 | 56.269 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 105 | mm | 0.42 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 52.7752 | mm | 0.211 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.0333, like the distance of the
  image.
- The space after surface 2, 6 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
