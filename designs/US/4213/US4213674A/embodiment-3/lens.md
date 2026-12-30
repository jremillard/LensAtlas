# Camera lens, 4 elements, 1 mm, f/2.8

- lens: US4213674A/embodiment-3
- source: US4213674A
- example: Embodiment 3 and claim 6, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 26
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Tessar form photographic lens". It has 4
elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a half field of 26
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.36697 | 0.11188 | 1.72916 / 54.7 | element 1 |
| 2 | 1.00072 | 0.0895 | air |  |
| 3 | -0.8668 | 0.0179 | 1.74077 / 27.8 | element 2 |
| 4 | 0.34416 | 0.02685 | air |  |
| 5 | 1.69121 | 0.0179 | 1.51118 / 51 | element 3 |
| 6 | 0.35354 | 0.09398 | 1.8061 / 40.9 | element 4 |
| 7 | -0.61841 | 0.775354 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.77532 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm is behind the last lens. The patent does not print the distance, so the last surface
  is taken.
- The table of Embodiment 3 prints R3 = 0.86680 without a minus sign. Claim 6 prints it with one,
  and only so the focal length and the image distance come out.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
