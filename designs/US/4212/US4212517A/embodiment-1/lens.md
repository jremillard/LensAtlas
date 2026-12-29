# Camera lens, 6 elements, 100 mm, f/1.8

- lens: US4212517A/embodiment-1
- source: US4212517A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.8
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/1.8, with a half field of
22.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 11.68 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.685 | 8.22 | 1.7 / 48.08 | element 1 |
| 2 | 436.925 | 0.54 | air |  |
| 3 | 40.448 | 9.65 | 1.7 / 48.08 | element 2 |
| 4 | 67.381 | 1.87 | air |  |
| 5 | 111.285 | 2.9 | 1.69895 / 30.12 | element 3 |
| 6 | 29.294 | 23.36 | air |  |
| 7 | -30.41 | 2.28 | 1.61293 / 37 | element 4 |
| 8 | 283.363 | 10.91 | 1.713 / 53.9 | element 5 |
| 9 | -40.666 | 0.35 | air |  |
| 10 | 469.11 | 5.79 | 1.713 / 53.9 | element 6 |
| 11 | -90.482 | 72.9847 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 72.97 | mm | 0.292 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aperture: the text gives F/1.8 for the lenses of this invention, not for this table alone.
- Stop: the text says that it is between surfaces r6 and r7. The middle of the space is taken.
