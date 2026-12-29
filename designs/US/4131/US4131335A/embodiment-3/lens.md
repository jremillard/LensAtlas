# Camera lens, 6 elements, 1 mm, f/2

- lens: US4131335A/embodiment-3
- source: US4131335A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 6
elements with spherical surfaces only. The focal length is 1 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.111 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.535 | 0.057 | 1.79952 / 42.24 | element 1 |
| 2 | 2.422 | 0.002 | air |  |
| 3 | 0.348 | 0.037 | 1.8061 / 40.92 | element 2 |
| 4 | 0.485 | 0.03 | air |  |
| 5 | 0.827 | 0.023 | 1.7847 / 26.22 | element 3 |
| 6 | 0.276 | 0.222 | air |  |
| 7 | -0.311 | 0.046 | 1.68893 / 31.08 | element 4 |
| 8 | -10.647 | 0.076 | 1.8061 / 40.92 | element 5 |
| 9 | -0.406 | 0.002 | air |  |
| 10 | -21.108 | 0.045 | 1.734 / 51.52 | element 6 |
| 11 | -0.935 | 0.750319 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.751 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aperture: the text gives F/2 for the lenses of this invention, not for this table alone.
- Stop: the text says that it is between the front group of three lenses and the rear group. The
  middle of the space is taken.
- Field: the text gives a full angle of 41 to 53 degrees for the whole family.
