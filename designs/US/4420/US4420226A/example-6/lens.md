# Zoom lens, 14 elements, 100 to 300 mm, f/5.6

- lens: US4420226A/example-6
- source: US4420226A
- example: Example 6, in text.md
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
| 1 | 100 | 5.6 | not given | 5.3645 | 38.703 | 27.2117 | 73.083585 |
| 2 | 200 | 5.6 | not given | 47.3645 | 19.6554 | 4.2593 | 73.083563 |
| 3 | 300 | 5.6 | not given | 61.3645 | 0.6078 | 9.3069 | 73.083559 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.5557 | 3 | 1.80518 / 25.4 | element 1 |
| 2 | 79.69741 | 7 | 1.58913 / 61.1 | element 2 |
| 3 | 1799.49036 | 0.2 | air |  |
| 4 | 109.77155 | 5 | 1.51633 / 64.1 | element 3 |
| 5 | 15889.36029 | d5 | air |  |
| 6 | -802.13188 | 1.5 | 1.6968 / 55.5 | element 4 |
| 7 | 50.31003 | 3.43431 | air |  |
| 8 | -57.55507 | 1.5 | 1.6968 / 55.5 | element 5 |
| 9 | 46.47856 | 3.59112 | 1.80518 / 25.4 | element 6 |
| 10 | 17995.27833 | d10 | air |  |
| 11 | 120.31193 | 5.46909 | 1.53172 / 48.9 | element 7 |
| 12 | -35.76971 | 2.4 | 1.80518 / 25.4 | element 8 |
| 13 | -63.69167 | d13 | air |  |
| 14 | 36.05473 | 4 | 1.61375 / 56.4 | element 9 |
| 15 | 73.18103 | 1 | air |  |
| 16 | 50.464504 | 2.5 | 1.80518 / 25.4 | element 10 |
| 17 | 22.82266 | 5 | 1.64769 / 33.8 | element 11 |
| 18 | 65.29793 | 37.49417 | air |  |
| 19 | 181.98705 | 3.5 | 1.60311 / 60.7 | element 12 |
| 20 | -134.91768 | 2.71899 | air |  |
| 21 | -29.32542 | 1.5 | 1.7725 / 49.6 | element 13 |
| 22 | 197.58324 | 3.85319 | 1.64769 / 33.8 | element 14 |
| 23 | -55.54766 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 300 | mm | 1.2 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
