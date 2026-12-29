# Camera lens, 4 elements, 100 mm, f/3.5

- lens: US4836665A/embodiment-1
- source: US4836665A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Objective lens". It has 4 elements with
spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.652 | 9.86 | 1.76684 / 46.76 | element 1 |
| 2 | 46.915 | 3.483 | air |  |
| 3 | -97.714 | 3.055 | 1.69895 / 30.09 | element 2 |
| 4 | 30.64 | 1.186 | air |  |
| 5 | 46.123 | 10.554 | 1.79668 / 45.42 | element 3 |
| 6 | -38.252 | 2.777 | 1.5168 / 64.12 | element 4 |
| 7 | -134.225 | 81.154943 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| f_element1 | focal length of element 1 in air |  | 91.287 | mm | 0.73 | printed | lens table of Embodiment 1 in text.md |
| f_element2 | focal length of element 2 in air |  | -33.049 | mm | 0.264 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 81.155 | mm | 0.325 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- The focal length of the cemented third component, surfaces 5 to 7: 36.848.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is behind the last lens. The distance is not printed.
- Field: the text gives an angle of view of 60 degrees or more for the lenses of this invention, not
  for this table alone.
