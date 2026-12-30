# Zoom lens, 18 elements, 11.129 to 109.24 mm

- lens: US4146305A/fig-8
- source: US4146305A
- example: Table for FIG. 8 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.129 to 109.24
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable lens which can have its focal
distance range easily changed". It has 18 elements with spherical surfaces only. The focal length is
11.129 to 109.24 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d6 | d11 | d14 | d33 |
|---|---|---|---|---|---|
| 1 | 11.129 | 0.8281 | 63.25 | 1.5 | 11.73 |
| 2 | 47.17 | 46.6361 | 11.4169 | 7.5281 | 11.73 |
| 3 | 109.24 | 60.5777 | 3.4896 | 1.5138 | 11.73 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 172.36 | 4 | 1.80518 / 25.4 | element 1 |
| 2 | 77.73 | 1.2 | air |  |
| 3 | 78.88 | 17 | 1.60311 / 60.7 | element 2 |
| 4 | -350.23 | 0.2 | air |  |
| 5 | 74.78 | 10.25 | 1.60311 / 60.7 | element 3 |
| 6 | 280.66 | d6 | air |  |
| 7 | 138.98 | 1.5 | 1.713 / 53.9 | element 4 |
| 8 | 25.29 | 8.42 | air |  |
| 9 | -35.7 | 1.5 | 1.713 / 53.9 | element 5 |
| 10 | 27.17 | 5 | 1.80518 / 25.4 | element 6 |
| 11 | 235.35 | d11 | air |  |
| 12 | -38.58 | 1.25 | 1.7725 / 49.7 | element 7 |
| 13 | 50.59 | 4 | 1.80518 / 25.4 | element 8 |
| 14 | -1267.41 | d14 | air |  |
| 15 | infinity | 2.5 | air | stop |
| 16 | -116.08 | 8.09 | 1.53256 / 45.9 | element 9 |
| 17 | -20.88 | 0.91 | air |  |
| 18 | -20.12 | 1.5 | 1.8061 / 40.9 | element 10 |
| 19 | -41.33 | 16.9 | air |  |
| 20 | 95.48 | 8.32 | 1.60311 / 60.7 | element 11 |
| 21 | -143.6 | 19.6 | air |  |
| 22 | -479.37 | 6.34 | 1.48749 / 70.1 | element 12 |
| 23 | -79.47 | 0.3 | air |  |
| 24 | 235.35 | 2.1 | 1.834 / 37.2 | element 13 |
| 25 | 57.37 | 10.79 | 1.64 / 60.02 | element 14 |
| 26 | -132.6 | 0.3 | air |  |
| 27 | 140.85 | 11.64 | 1.48749 / 70.1 | element 15 |
| 28 | -43.22 | 2 | 1.7495 / 35.2 | element 16 |
| 29 | -350.23 | 0.3 | air |  |
| 30 | 56.82 | 6.94 | 1.48749 / 70.1 | element 17 |
| 31 | 2040.02 | 3 | air |  |
| 32 | infinity | 65 | 1.51633 / 64.1 | element 18 |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.129 | mm | 0.0445 | printed | Table for FIG. 8 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.73 | mm | 0.08 | printed | Table for FIG. 8 in text.md |
| f_2 | focal length | position 2 | 47.17 | mm | 0.189 | printed | Table for FIG. 8 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 11.73 | mm | 0.08 | printed | Table for FIG. 8 in text.md |
| f_3 | focal length | position 3 | 109.24 | mm | 0.437 | printed | Table for FIG. 8 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 11.73 | mm | 0.08 | printed | Table for FIG. 8 in text.md |
| f_a | focal length of the first (focusing) group | surfaces 1 to 6 | 103.76 | mm | 0.208 | printed | text.md, below the first table |
| f_b | focal length of the second (variator) group | surfaces 7 to 11 | -21.23 | mm | 0.042 | printed | text.md, below the first table |
| f_c | focal length of the third (compensator) group | surfaces 12 to 14 | -53.48 | mm | 0.107 | printed | text.md, below the first table |
| f_d | focal length of the front fixed group | surfaces 16 to 19 | 845.56 | mm | 1.691 | printed | text.md, below the first table |
| f_e | focal length of the middle group | surfaces 20 to 21 | 96.35 | mm | 0.193 | printed | text.md, below the first table |
| f_f | focal length of the rear group | surfaces 22 to 31 | 59.07 | mm | 0.118 | printed | text.md, below the first table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 1 is printed as 1972.36. Used: 172.36. With it the focal length of the first group is
  103.76, the three focal lengths agree and the image stays at 11.77 (printed 11.73) at all three
  positions; as printed the first group has 172.4.
- The space D11 of the short position is printed as "62.253" in the zoom table and as 63.25 in the
  lens table. Used: 63.25; only then the three moving spaces add up to the same length (65.58) at
  all positions.
- Surface 32 to 33 is the color-splitting prism (65 mm of glass 1.51633) of a television camera.
- The patent prints no F-number.
- Radius 26 is printed as "-132/60". Used: -132.60.
- The table was read by an AI from the text of the patent and traced before it was taken.
