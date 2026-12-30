# Camera lens, 6 elements, 1 mm, f/2

- lens: US4131335A/embodiment-10
- source: US4131335A
- example: Embodiment 10 in text.md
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
- Stop: 0.125 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.5886 | 0.07 | 1.80922 / 39.62 | element 1 |
| 2 | 2.1104 | 0.002 | air |  |
| 3 | 0.3385 | 0.0444 | 1.83945 / 42.72 | element 2 |
| 4 | 0.4748 | 0.0256 | air |  |
| 5 | 0.7149 | 0.0195 | 1.79177 / 26.22 | element 3 |
| 6 | 0.2678 | 0.25 | air |  |
| 7 | -0.2793 | 0.0189 | 1.70443 / 30.12 | element 4 |
| 8 | -4.7249 | 0.0873 | 1.80922 / 39.62 | element 5 |
| 9 | -0.3486 | 0.002 | air |  |
| 10 | 62.2371 | 0.0328 | 1.76076 / 47.87 | element 6 |
| 11 | -1.0361 | 0.7565 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.005 | printed | Embodiment 10 in text.md |
| bf | paraxial focus from the last surface |  | 0.7565 | mm | 0.002 | printed | Embodiment 10 in text.md |
| f12 | focal length of the first two lenses (surfaces 1 to 4) |  | 0.547 | mm | 0.01 | printed | Embodiment 10 in text.md, f_12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints "f = 0.1"; the table is for f = 1.0, like the other embodiments, and the printed
  back focal length of 0.7565 follows.
- Aperture and field: The text gives F/2 and a full field of 41 to 53 degrees for the whole family
  of lenses, not for this table alone.
- Stop: the text says that it is between the front group of three lenses and the rear group. The
  middle of the space is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
