# Zoom lens, 7 elements, 1 to 1.5698 mm, f/3.2

- lens: US4323302A/embodiment-7
- source: US4323302A
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.5698
- f_number: 3.2
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system". It has 7
elements with spherical surfaces only. The focal length is 1 to 1.5698 mm at f/3.2, with a half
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
| 1 | 1 | 3.2 | 36.7 | 0.733 | 1.344 |
| 2 | 1.5698 | 3.2 | not given | 0.034 | 1.759126 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5607 | 0.134 | 1.8044 / 39.62 | element 1 |
| 2 | 0.5778 | 0.293 | air |  |
| 3 | -1.5359 | 0.138 | 1.79952 / 42.24 | element 2 |
| 4 | 2.6583 | 0.006 | air |  |
| 5 | 1.3427 | 0.172 | 1.72342 / 37.95 | element 3 |
| 6 | -1.9997 | d6 | air |  |
| 7 | 1.6325 | 0.14 | 1.61484 / 51.17 | element 4 |
| 8 | -3.1941 | 0.014 | air |  |
| 9 | 0.7374 | 0.172 | 1.62374 / 47.1 | element 5 |
| 10 | 2.8402 | 0.167 | air |  |
| 11 | -1.3876 | 0.123 | 1.7847 / 26.22 | element 6 |
| 12 | 0.7343 | 0.052 | air |  |
| 13 | 2.7624 | 0.069 | 1.6393 / 44.88 | element 7 |
| 14 | -0.725 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.018 | printed | Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.344 | mm | 0.006 | printed | Embodiment 7 in text.md |
| f_II | focal length of the rear group | surfaces 7 to 14 | 1.182 | mm | 0.004 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a shortest focal length of 1.
- The aperture f/3.2 is from the general text. It also gives a zoom ratio of 1.62; the longest focal
  length in the table of positions is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
