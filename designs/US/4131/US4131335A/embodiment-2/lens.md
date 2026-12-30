# Camera lens, 6 elements, 1 mm, f/2

- lens: US4131335A/embodiment-2
- source: US4131335A
- example: Embodiment 2 in text.md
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
- Stop: 0.095 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.625 | 0.066 | 1.8044 / 39.62 | element 1 |
| 2 | 3.58 | 0.002 | air |  |
| 3 | 0.343 | 0.053 | 1.8044 / 39.62 | element 2 |
| 4 | 0.512 | 0.0022 | air |  |
| 5 | 0.814 | 0.031 | 1.84666 / 23.9 | element 3 |
| 6 | 0.277 | 0.19 | air |  |
| 7 | -0.335 | 0.049 | 1.68893 / 31.08 | element 4 |
| 8 | -1.518 | 0.077 | 1.8061 / 40.92 | element 5 |
| 9 | -0.495 | 0.002 | air |  |
| 10 | -5.346 | 0.042 | 1.734 / 51.52 | element 6 |
| 11 | -0.629 | 0.8167394 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.025 | printed | Embodiment 2 in text.md |
| f12 | focal length of the first two lenses (surfaces 1 to 4) |  | 0.51 | mm | 0.01 | printed | Embodiment 2 in text.md, f_12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers have three decimals only, so the calculated focal length is 1.0125.
- Aperture and field: The text gives F/2 and a full field of 41 to 53 degrees for the whole family
  of lenses, not for this table alone.
- Stop: the text says that it is between the front group of three lenses and the rear group. The
  middle of the space is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
