# Zoom lens, 14 elements, 100 to 300 mm, f/5.6

- lens: US4420226A/example-4
- source: US4420226A
- example: Example 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 300
- f_number: 5.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of short total length". It has 14
elements with spherical surfaces only. The focal length is 100 to 300 mm at f/5.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 5.6 | not given | 5.3717 | 38.7519 | 27.2117 | 76.754792 |
| 2 | 200 | 5.6 | not given | 47.3717 | 19.7043 | 4.2593 | 76.754742 |
| 3 | 300 | 5.6 | not given | 61.3717 | 0.6567 | 9.3069 | 76.75469 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.09288 | 3 | 1.80518 / 25.4 | element 1 |
| 2 | 79.3862 | 7 | 1.58913 / 61.1 | element 2 |
| 3 | 1862.40677 | 0.2 | air |  |
| 4 | 109.95322 | 5 | 1.51633 / 64.1 | element 3 |
| 5 | 11688.75528 | d5 | air |  |
| 6 | -659.48327 | 1.5 | 1.6968 / 55.5 | element 4 |
| 7 | 50.75848 | 3.39374 | air |  |
| 8 | -58.20752 | 1.5 | 1.6968 / 55.5 | element 5 |
| 9 | 45.96319 | 3.59112 | 1.80518 / 25.4 | element 6 |
| 10 | 5835.31044 | d10 | air |  |
| 11 | 117.01736 | 5.46909 | 1.53172 / 48.9 | element 7 |
| 12 | -34.6707 | 2.4 | 1.80518 / 25.4 | element 8 |
| 13 | -63.11394 | d13 | air |  |
| 14 | 36.46918 | 4 | 1.641 / 56.9 | element 9 |
| 15 | 86.68257 | 1 | air |  |
| 16 | 58.40588 | 2.5 | 1.80518 / 25.4 | element 10 |
| 17 | 28.51184 | 3.95989 | 1.5927 / 35.3 | element 11 |
| 18 | 71.01742 | 35.25631 | air |  |
| 19 | 127.66903 | 3.5 | 1.51602 / 56.8 | element 12 |
| 20 | -108.37253 | 2.46855 | air |  |
| 21 | -29.05086 | 1.5 | 1.7725 / 49.6 | element 13 |
| 22 | 251.80093 | 3.85319 | 1.64769 / 33.8 | element 14 |
| 23 | -61.00145 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 300 | mm | 1.2 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- Correction: d17 is printed as 2.95989. Used here: 3.95989, as in the other examples. With it the
  printed focal lengths come out exactly, with the printed number they are 3 % longer.
