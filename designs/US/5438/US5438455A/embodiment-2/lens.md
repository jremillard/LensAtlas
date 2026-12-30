# Camera lens, 10 elements, 490 mm, f/4.08

- lens: US5438455A/embodiment-2
- source: US5438455A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 490
- f_number: 4.08
- half_field_deg: not given
- magnification: -0.1102
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Internal focus telephoto lens for an auto focus
camera". It has 10 elements with spherical surfaces only. The focal length is 490 mm at f/4.08.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 5177.59 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 157.931 | 18.4 | 1.49782 / 82.6 | element 1 |
| 2 | -483.797 | 0.5 | air |  |
| 3 | 153.844 | 14.5 | 1.49782 / 82.6 | element 2 |
| 4 | -2187.02 | 4.1 | air |  |
| 5 | -583.446 | 5.8 | 1.7495 / 35.2 | element 3 |
| 6 | 315.144 | 57.9 | air |  |
| 7 | 114.678 | 4.7 | 1.6968 / 55.6 | element 4 |
| 8 | 51.327 | 15 | 1.59319 / 67.9 | element 5 |
| 9 | 231.972 | 7.7131 | air |  |
| 10 | -1017.171 | 3.7 | 1.77279 / 49.4 | element 6 |
| 11 | 112.771 | 10 | air |  |
| 12 | -323.225 | 6.5 | 1.84666 / 23.8 | element 7 |
| 13 | -75.897 | 3.3 | 1.6935 / 53.8 | element 8 |
| 14 | 159.335 | 13.0823 | air |  |
| 15 | 612.718 | 7.6 | 1.49782 / 82.6 | element 9 |
| 16 | -75.056 | 4 | 1.68893 / 31.1 | element 10 |
| 17 | -104.451 | 88.7 | air |  |
| 18 | infinity | 2 | 1.5168 / 64.1 |  |
| 19 | infinity | 169.203 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 490 | mm | 1.96 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 115.204 | mm | 0.461 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.1102, like the distance of the
  image.
- The space after surface 9, 14 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
