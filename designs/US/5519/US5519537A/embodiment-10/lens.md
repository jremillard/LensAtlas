# Projection lens, 5 elements, 130 mm, f/5.6

- lens: US5519537A/embodiment-10
- source: US5519537A
- example: Embodiment 10, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 130
- f_number: 5.6
- half_field_deg: 22.15
- magnification: -0.0316
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Retrofocus projection lens".
It has 5 elements with spherical surfaces only. The focal length is 130 mm at f/5.6, with a half
field of 22.15 degrees. It is used at a magnification of -0.0316.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 4136.79 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.15 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 215.53737 | 3.2 | 1.622994 / 58.12 | element 1 |
| 2 | 54.97765 | 56.73 | air |  |
| 3 | 90.17594 | 8.29 | 1.639803 / 34.57 | element 2 |
| 4 | -153.85212 | 16.54 | air |  |
| 5 | infinity | 7.16 | air | stop |
| 6 | -61.37445 | 18.49 | 1.784715 / 25.7 | element 3 |
| 7 | 209.52765 | 3.34 | air |  |
| 8 | -107.01537 | 5.85 | 1.622994 / 58.12 | element 4 |
| 9 | -63.83131 | 0.3 | air |  |
| 10 | 1409.19121 | 9.1 | 1.677901 / 55.52 | element 5 |
| 11 | -73.61622 | 200.1621 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 130 | mm | 0.52 | printed | lens table of Embodiment 10 in text.md |
| f_element1 | focal length of element 1 in air |  | -118.89 | mm | 0.951 | printed | lens table of Embodiment 10 in text.md |
| f_element2 | focal length of element 2 in air |  | 89.45 | mm | 0.716 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification of the projection, 31.65, but no object distance. The object
  distance and the last thickness are calculated from it.
