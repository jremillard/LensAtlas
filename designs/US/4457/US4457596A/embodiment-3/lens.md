# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4457596A/embodiment-3
- source: US4457596A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 31.15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Behind diaphragm lens". It has 5 elements with
spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 31.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.485 | 6.5713 | 1.7481 / 52.1 | element 1 |
| 2 | 51.999 | 0.2857 | air |  |
| 3 | 51.524 | 4.5713 | 1.80411 / 46.4 | element 2 |
| 4 | 68.035 | 2.7142 | air |  |
| 5 | -152.379 | 2.5714 | 1.69895 / 30.1 | element 3 |
| 6 | 29.482 | 2.9485 | air |  |
| 7 | 71.407 | 8.5712 | 1.80218 / 44.7 | element 4 |
| 8 | -28.768 | 2 | 1.6779 / 55.6 | element 5 |
| 9 | -129.088 | 77.890611 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| f_element1 | focal length of element 1 in air |  | 87.1 | mm | 0.697 | printed | lens table of Embodiment 3 in text.md |
| f_element2 | focal length of element 2 in air |  | 235 | mm | 1.88 | printed | lens table of Embodiment 3 in text.md |
| f_element3 | focal length of element 3 in air |  | -35.1 | mm | 0.281 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 77.9 | mm | 0.312 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is behind the last lens. Its distance is not printed.
