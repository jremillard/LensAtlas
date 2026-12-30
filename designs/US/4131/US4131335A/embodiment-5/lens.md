# Camera lens, 6 elements, 1 mm, f/2

- lens: US4131335A/embodiment-5
- source: US4131335A
- example: Embodiment 5 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 6
elements with spherical surfaces only. The focal length is 1 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.101 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.622 | 0.061 | 1.79952 / 42.24 | element 1 |
| 2 | 3.373 | 0.002 | air |  |
| 3 | 0.338 | 0.047 | 1.79952 / 42.24 | element 2 |
| 4 | 0.482 | 0.026 | air |  |
| 5 | 0.827 | 0.021 | 1.7847 / 26.22 | element 3 |
| 6 | 0.281 | 0.202 | air |  |
| 7 | -0.32 | 0.044 | 1.68893 / 31.08 | element 4 |
| 8 | -9.853 | 0.073 | 1.8061 / 40.92 | element 5 |
| 9 | -0.409 | 0.002 | air |  |
| 10 | -11.767 | 0.052 | 1.757 / 47.87 | element 6 |
| 11 | -0.967 | 0.7554201 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.005 | printed | Embodiment 5 in text.md |
| f12 | focal length of the first two lenses (surfaces 1 to 4) |  | 0.532 | mm | 0.01 | printed | Embodiment 5 in text.md, f_12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture and field: The text gives F/2 and a full field of 41 to 53 degrees for the whole family
  of lenses, not for this table alone.
- Stop: the text says that it is between the front group of three lenses and the rear group. The
  middle of the space is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
