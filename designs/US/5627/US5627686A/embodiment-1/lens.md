# Camera lens, 7 elements, 85 mm, f/1.43

- lens: US5627686A/embodiment-1
- source: US5627686A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- f_number: 1.43
- half_field_deg: 14.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Large-aperture medium-range telephoto lens
system". It has 7 elements with spherical surfaces only. The focal length is 85 mm at f/1.43, with a
half field of 14.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 2.65 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.7281 | 11.1 | 1.7481 / 52.28 | element 1 |
| 2 | 255.5724 | 1 | air |  |
| 3 | 41.6456 | 7.6 | 1.80218 / 44.69 | element 2 |
| 4 | 63.2919 | 4 | air |  |
| 5 | 147.1509 | 2.4 | 1.73038 / 25.48 | element 3 |
| 6 | 27.5278 | 17 | air |  |
| 7 | 54.0728 | 3.6 | 1.80454 / 39.61 | element 4 |
| 8 | 191.9587 | 5.3 | air |  |
| 9 | -47.881 | 2 | 1.69895 / 30.05 | element 5 |
| 10 | 70.7529 | 3.3 | air |  |
| 11 | -75.9563 | 9.9 | 1.80218 / 44.69 | element 6 |
| 12 | -52.8729 | 0.2 | air |  |
| 13 | 88.9017 | 7.1 | 1.80218 / 44.69 | element 7 |
| 14 | -82.5631 | 38.208912 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 38.21 | mm | 0.153 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 2, 6 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
- Stop: the text puts it behind the first lens of the third lens unit.
