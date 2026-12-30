# Telephoto lens, 10 elements, 100 to 100.54 mm, f/2

- lens: US4558928A/embodiment-1
- source: US4558928A
- example: Embodiment 1 in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 100.54
- f_number: 2
- half_field_deg: 6.85
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Olympus Optical Co., Ltd. from the patent "Focusing method for a telephoto lens
system". It has 10 elements with spherical surfaces only. The focal length is 100 to 100.54 mm at
f/2, with a half field of 6.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: 5.22 behind surface 13, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | d8 | d10 | d13 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | infinity | 2 | 9.8 | 4.58 | 22 | 32.06672 |
| 2 | 100.54 | 3056 | not given | 12.01 | 4.82 | 19.55 | 32.05707 |
| 3 | 100.01 | 1031 | not given | 16.61 | 5.65 | 14.13 | 32.06814 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.723 | 10.27 | 1.497 / 81.61 | element 1 |
| 2 | -295.473 | 0.2 | air |  |
| 3 | 46.505 | 6.66 | 1.617 / 62.79 | element 2 |
| 4 | 171.355 | 3 | air |  |
| 5 | -576.598 | 2.73 | 1.65412 / 39.7 | element 3 |
| 6 | 30.885 | 2.78 | air |  |
| 7 | 39.886 | 6.09 | 1.497 / 81.61 | element 4 |
| 8 | 336.723 | d8 | air |  |
| 9 | -163.418 | 3.1 | 1.50378 / 66.81 | element 5 |
| 10 | 99.461 | d10 | air |  |
| 11 | 320.766 | 3.89 | 1.68893 / 31.08 | element 6 |
| 12 | -49.512 | 1.67 | 1.52682 / 51.12 | element 7 |
| 13 | 30.977 | d13 | air |  |
| 14 | 71.958 | 3.67 | 1.788 / 47.43 | element 8 |
| 15 | -42.169 | 1.4 | air |  |
| 16 | -39.083 | 1.38 | 1.60342 / 38.01 | element 9 |
| 17 | 26.172 | 4.13 | 1.6779 / 55.33 | element 10 |
| 18 | -833.973 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two parts of the middle group move by different amounts to focus on near objects. The film stays
  in place: calculated object distances for a fixed film are 3047 and 1031, printed 3056 and 1031.
- The table was read by an AI from the text of the patent and traced before it was taken.
