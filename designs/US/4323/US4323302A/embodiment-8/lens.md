# Zoom lens, 7 elements, 1 to 1.6191 mm, f/3.2

- lens: US4323302A/embodiment-8
- source: US4323302A
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.6191
- f_number: 3.2
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system". It has 7
elements with spherical surfaces only. The focal length is 1 to 1.6191 mm at f/3.2, with a half
field of 36.7 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 |
|---|---|---|---|---|---|
| 1 | 1 | 3.2 | 36.7 | 0.777 | 1.293 |
| 2 | 1.6191 | 3.2 | not given | 0.034 | 1.737727 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5837 | 0.069 | 1.726 / 53.56 | element 1 |
| 2 | 0.5654 | 0.31 | air |  |
| 3 | -1.4697 | 0.067 | 1.72916 / 54.68 | element 2 |
| 4 | 2.8766 | 0.005 | air |  |
| 5 | 1.2186 | 0.19 | 1.60729 / 49.29 | element 3 |
| 6 | -1.7873 | d6 | air |  |
| 7 | 1.3587 | 0.279 | 1.60729 / 49.29 | element 4 |
| 8 | -1.8865 | 0.014 | air |  |
| 9 | 0.6446 | 0.101 | 1.61484 / 51.17 | element 5 |
| 10 | 2.3631 | 0.107 | air |  |
| 11 | -2.1009 | 0.1837 | 1.80518 / 25.43 | element 6 |
| 12 | 0.6389 | 0.086 | air |  |
| 13 | -78.4331 | 0.077 | 1.59551 / 39.21 | element 7 |
| 14 | -0.7442 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.018 | printed | Embodiment 8 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.293 | mm | 0.006 | printed | Embodiment 8 in text.md |
| f_II | focal length of the rear group | surfaces 7 to 14 | 1.182 | mm | 0.004 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a shortest focal length of 1.
- The aperture f/3.2 is from the general text. It also gives a zoom ratio of 1.62; the longest focal
  length in the table of positions is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
