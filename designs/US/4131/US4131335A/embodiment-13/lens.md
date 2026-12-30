# Camera lens, 6 elements, 1 mm, f/2

- lens: US4131335A/embodiment-13
- source: US4131335A
- example: Embodiment 13, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 6
elements with spherical surfaces only. The focal length is 1 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.

## System

- Object at infinity.
- Stop: 0.1097 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.7303 | 0.0592 | 1.83932 / 37.19 | element 1 |
| 2 | 7.5746 | 0.0022 | air |  |
| 3 | 0.4184 | 0.0477 | 1.83932 / 37.19 | element 2 |
| 4 | 0.6068 | 0.0303 | air |  |
| 5 | 1.8122 | 0.024 | 1.79192 / 25.71 | element 3 |
| 6 | 0.3432 | 0.2194 | air |  |
| 7 | -0.3075 | 0.0322 | 1.72311 / 29.51 | element 4 |
| 8 | -1.2595 | 0.08 | 1.79013 / 44.18 | element 5 |
| 9 | -0.4037 | 0.0022 | air |  |
| 10 | -50.5607 | 0.0582 | 1.75844 / 52.33 | element 6 |
| 11 | -0.7067 | 0.838659 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 13 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.8385 | mm | 0.006 | printed | lens table of Embodiment 13 in text.md |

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
- Index: The text says that the refractive index is at the e line.
