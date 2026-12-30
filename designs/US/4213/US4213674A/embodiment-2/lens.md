# Camera lens, 4 elements, 1 mm, f/2.8

- lens: US4213674A/embodiment-2
- source: US4213674A
- example: Embodiment 2, in text.md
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
| 1 | 0.39195 | 0.12026 | 1.788 / 47.4 | element 1 |
| 2 | 0.9018 | 0.06681 | air |  |
| 3 | -0.98315 | 0.02227 | 1.71736 / 29.5 | element 2 |
| 4 | 0.36465 | 0.03563 | air |  |
| 5 | 1.37379 | 0.02227 | 1.54041 / 51 | element 3 |
| 6 | 0.38749 | 0.12471 | 1.788 / 47.4 | element 4 |
| 7 | -0.63691 | 0.809367 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.80937 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm is behind the last lens. The patent does not print the distance, so the last surface
  is taken.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
