# Zoom lens, 9 elements, 28.8 to 44 mm, f/2.86

- lens: US4157212A/example-1
- source: US4157212A
- example: Example 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 44
- f_number: 2.86
- half_field_deg: 37.6 to 26.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Large aperture miniature
wide-angle zoom lens system". It has 9 elements with spherical surfaces only. The focal length is
28.8 to 44 mm at f/2.86, with a half field of 37.6 to 26.15 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d18 |
|---|---|---|---|---|---|
| 1 | 28.8 | 2.86 | 37.6 | 19.829 | 37.18298 |
| 2 | 35 | 2.86 | 32 | 10.707 | 41.99104 |
| 3 | 44 | 2.86 | 26.15 | 2.04 | 48.97034 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.187 | 3.6 | 1.58913 / 61.1 | element 1 |
| 2 | 339.741 | 0.1 | air |  |
| 3 | 90.633 | 1.6 | 1.8061 / 40.9 | element 2 |
| 4 | 19.167 | 7.46 | air |  |
| 5 | -400 | 1.6 | 1.64 / 60.2 | element 3 |
| 6 | 49.487 | 3.26 | air |  |
| 7 | 34 | 3 | 1.80518 / 25.4 | element 4 |
| 8 | 94.65 | d8 | air |  |
| 9 | 81.015 | 3 | 1.7725 / 49.7 | element 5 |
| 10 | -66.82 | 2.03 | air |  |
| 11 | 21.5 | 7 | 1.65844 / 50.9 | element 6 |
| 12 | 94.396 | 1.99 | air |  |
| 13 | -62.9 | 4.28 | 1.84666 / 23.9 | element 7 |
| 14 | 21.928 | 3.59 | air |  |
| 15 | -350 | 2.6 | 1.58267 / 46.4 | element 8 |
| 16 | -31.044 | 0.1 | air |  |
| 17 | -250 | 3.16 | 1.51633 / 64.1 | element 9 |
| 18 | -28.889 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 44 | mm | 0.176 | printed | Example 1 in text.md |
| f_a | focal length of the front group | surfaces 1 to 8 | -43.732 | mm | 0.1 | printed | F_a in text.md |
| f_b | focal length of the rear group | surfaces 9 to 18 | 33.912 | mm | 0.1 | printed | F_b in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not say where the diaphragm is.
- The table was read by an AI from the text of the patent and traced before it was taken.
