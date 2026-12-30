# Zoom lens, 18 elements, 7.238 to 68.79 mm

- lens: US4256371A/table
- source: US4256371A
- example: the lens table in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.238 to 68.79
- half_field_deg: 27.1 to 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens with extended variable focal length
range". It has 18 elements with spherical surfaces only. The focal length is 7.238 to 68.79 mm, with
a half field of 27.1 to 2.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 17. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.8 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d6 | d11 | d16 | d33 |
|---|---|---|---|---|---|---|
| 1 | 7.238 | 27.1 | 1 | 68.654 | 2.006 | 14.67086 |
| 2 | 15.72 | not given | 14.826 | 47.639 | 9.195 | 14.67093 |
| 3 | 68.79 | 2.9 | 28.652 | 12.561 | 30.446 | 14.67097 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 191.7 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 58.385 | 0.366 | air |  |
| 3 | 62.232 | 8.5 | 1.64 / 60.2 | element 2 |
| 4 | -168.79 | 0.2 | air |  |
| 5 | 43.4021 | 6.5 | 1.64 / 60.2 | element 3 |
| 6 | 207.42 | d6 | air |  |
| 7 | 267.23 | 1 | 1.713 / 54 | element 4 |
| 8 | 18.235 | 5.3 | air |  |
| 9 | -29.654 | 0.7 | 1.6968 / 55.7 | element 5 |
| 10 | 18.9525 | 4.5 | 1.80518 / 25.5 | element 6 |
| 11 | 125.36 | d11 | air |  |
| 12 | 5852.3 | 1.19 | 1.80518 / 25.4 | element 7 |
| 13 | 43.22 | 6.98 | 1.64 / 60.2 | element 8 |
| 14 | -37.9 | 0.2 | air |  |
| 15 | 38.2234 | 3.7 | 1.6516 / 58.6 | element 9 |
| 16 | 224.952 | d16 | air |  |
| 17 | -60.061 | 0.7 | 1.6516 / 58.6 | element 10 |
| 18 | 21.63 | 2.3 | 1.80518 / 25.4 | element 11 |
| 19 | 50.002 | 2.35 | air |  |
| 20 | infinity | 11 | 1.63854 / 55.4 | beam splitter |
| 21 | infinity | 6.06 | air |  |
| 22 | 21.63 | 3.37 | 1.762 / 40.2 | element 12 |
| 23 | 63.98 | 2.62 | air |  |
| 24 | 12.0776 | 3.07 | 1.713 / 54 | element 13 |
| 25 | 29.918 | 1.83 | 1.80518 / 25.4 | element 14 |
| 26 | 8.5258 | 6.07 | air |  |
| 27 | -13.987 | 1 | 1.80518 / 25.4 | element 15 |
| 28 | 57.565 | 3.96 | 1.6779 / 55.3 | element 16 |
| 29 | -19.74 | 0.41 | air |  |
| 30 | 117.089 | 2.03 | 1.66446 / 35.8 | element 17 |
| 31 | -32.11 | 0.1 | air |  |
| 32 | 21.7328 | 2.13 | 1.58144 / 40.7 | element 18 |
| 33 | -132.36 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.238 | mm | 0.029 | printed | the lens table in text.md |
| f_2 | focal length | position 2 | 15.72 | mm | 0.0629 | printed | the lens table in text.md |
| f_3 | focal length | position 3 | 68.79 | mm | 0.275 | printed | the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent is about a zoom that can move all its groups together for a wider range. Only the
  ordinary zoom range is tabulated.
- The table was read by an AI from the text of the patent and traced before it was taken.
