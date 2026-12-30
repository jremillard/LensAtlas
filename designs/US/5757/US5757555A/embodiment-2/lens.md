# Camera lens, 9 elements, 294 mm, f/4.08

- lens: US5757555A/embodiment-2
- source: US5757555A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 294
- f_number: 4.08
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Internal focusing type telephoto lens". It has 9
elements with spherical surfaces only. The focal length is 294 mm at f/4.08.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.7809 | 4 | 1.79631 / 40.9 | element 1 |
| 2 | 76.9969 | 11 | 1.49782 / 82.52 | element 2 |
| 3 | 648.8858 | 65.6 | air |  |
| 4 | 52.3582 | 2.9 | 1.79631 / 40.9 | element 3 |
| 5 | 36.4283 | 12.7 | 1.49782 / 82.52 | element 4 |
| 6 | 490.6807 | 28.67945 | air |  |
| 7 | -169.6578 | 2 | 1.796681 / 45.37 | element 5 |
| 8 | 159.2144 | 2 | air |  |
| 9 | -369.6737 | 6 | 1.80384 / 33.89 | element 6 |
| 10 | -34.8865 | 2 | 1.64 / 60.03 | element 7 |
| 11 | 48.7079 | 11.92087 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 91.502 | 5.5 | 1.48749 / 70.41 | element 8 |
| 14 | -66.3533 | 3 | 1.79504 / 28.56 | element 9 |
| 15 | -95.3198 | 109.391862 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294 | mm | 1.18 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 109.3912 | mm | 0.438 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 11 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
