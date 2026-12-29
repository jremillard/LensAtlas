# Projection lens, 5 elements, 135 mm, f/5.6

- lens: US5519537A/embodiment-3
- source: US5519537A
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 135
- f_number: 5.6
- half_field_deg: 20.93
- magnification: -0.0316
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Retrofocus projection lens".
It has 5 elements with spherical surfaces only. The focal length is 135 mm at f/5.6, with a half
field of 20.93 degrees. It is used at a magnification of -0.0316.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 4298.563 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.93 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 293.81345 | 3.2 | 1.648497 / 53.03 | element 1 |
| 2 | 60.17323 | 44.71 | air |  |
| 3 | 98.51502 | 9.67 | 1.647693 / 33.84 | element 2 |
| 4 | -159.3889 | 21.82 | air |  |
| 5 | infinity | 5.21 | air | stop |
| 6 | -56.20182 | 21 | 1.755198 / 27.53 | element 3 |
| 7 | 236.93186 | 3.61 | air |  |
| 8 | -96.23521 | 6.06 | 1.620408 / 60.34 | element 4 |
| 9 | -58.86392 | 0.3 | air |  |
| 10 | 325.86812 | 9.43 | 1.589128 / 61.25 | element 5 |
| 11 | -70.55662 | 207.1501 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 135 | mm | 0.54 | printed | lens table of Embodiment 3 in text.md |
| f_element1 | focal length of element 1 in air |  | -116.8 | mm | 0.934 | printed | lens table of Embodiment 3 in text.md |
| f_element2 | focal length of element 2 in air |  | 94.75 | mm | 0.758 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification of the projection, 31.65, but no object distance. The object
  distance and the last thickness are calculated from it.
