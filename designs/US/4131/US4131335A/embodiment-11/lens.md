# Camera lens, 6 elements, 1 mm, f/2

- lens: US4131335A/embodiment-11
- source: US4131335A
- example: Embodiment 11, in text.md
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
- Stop: 0.1092 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.5715 | 0.0894 | 1.81077 / 40.95 | element 1 |
| 2 | 2.5341 | 0.002 | air |  |
| 3 | 0.3809 | 0.0468 | 1.81077 / 40.95 | element 2 |
| 4 | 0.5125 | 0.0291 | air |  |
| 5 | 1.0418 | 0.0204 | 1.79192 / 25.71 | element 3 |
| 6 | 0.307 | 0.2184 | air |  |
| 7 | -0.306 | 0.0212 | 1.70443 / 30.12 | element 4 |
| 8 | -7.3319 | 0.1014 | 1.81077 / 40.95 | element 5 |
| 9 | -0.3949 | 0.002 | air |  |
| 10 | 2.9394 | 0.0453 | 1.76076 / 47.87 | element 6 |
| 11 | -1.3192 | 0.75626 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 11 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.756 | mm | 0.006 | printed | lens table of Embodiment 11 in text.md |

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
