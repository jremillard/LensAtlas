# Zoom lens, 16 elements, 72 to 195 mm, f/4.1

- lens: US11553120B2/example-1
- source: US11553120B2
- example: Numerical example 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.04 to 194.61
- f_number: 4.1
- half_field_deg: 16.7 to 6.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Optical element, optical system, and image
pickup apparatus". It has 16 elements with spherical surfaces only. The patent is about an
antireflection film; this zoom lens is the example of its use. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.7 degrees at the weakest magnification.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d8 | d15 | d18 |
|---|---|---|---|---|
| 1 | 72.04 | 1.9 | 28.62 | 15.4 |
| 2 | 118.41 | 24.24 | 19.02 | 2.65 |
| 3 | 194.61 | 38.67 | 1.85 | 5.39 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.199 | 3.7 | 1.48749 / 70.2 | element 1 |
| 2 | 439.052 | 13.58 | air |  |
| 3 | 101.882 | 2.1 | 1.72151 / 29.2 | element 2 |
| 4 | 59.95 | 0.06 | air |  |
| 5 | 60.744 | 5.85 | 1.497 / 81.5 | element 3 |
| 6 | 354.564 | 0.15 | air |  |
| 7 | 84.761 | 5 | 1.497 / 81.5 | element 4 |
| 8 | -1942.711 | d8 | air |  |
| 9 | -209.243 | 1.4 | 1.804 / 46.6 | element 5 |
| 10 | 36.605 | 4 | air |  |
| 11 | -74.331 | 1.4 | 1.51633 / 64.1 | element 6 |
| 12 | 37.493 | 3.9 | 1.84666 / 23.9 | element 7 |
| 13 | infinity | 1.42 | air |  |
| 14 | -63.504 | 1.4 | 1.7495 / 35.3 | element 8 |
| 15 | -164.753 | d15 | air |  |
| 16 | 193.017 | 5.8 | 1.62299 / 58.2 | element 9 |
| 17 | -29.975 | 1.5 | 1.762 / 40.1 | element 10 |
| 18 | -69.214 | d18 | air |  |
| 19 | infinity | 1.2 | air | stop |
| 20 | 38.745 | 4.8 | 1.60311 / 60.6 | element 11 |
| 21 | -656.147 | 0.2 | air |  |
| 22 | 36.505 | 5 | 1.497 / 81.5 | element 12 |
| 23 | -153.29 | 1.94 | 1.8061 / 40.9 | element 13 |
| 24 | 36.711 | 32.6 | air |  |
| 25 | -771.749 | 3.5 | 1.60311 / 60.6 | element 14 |
| 26 | -62.378 | 8.66 | air |  |
| 27 | -27.517 | 1.6 | 1.6968 / 55.5 | element 15 |
| 28 | -62.646 | 0.15 | air |  |
| 29 | 111.026 | 3 | 1.5927 / 35.5 | element 16 |
| 30 | infinity | 53.37436 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.04 | mm | 0.1 | printed | table 5 (numerical example 1) in text.md |
| f_2 | focal length | position 2 | 118.41 | mm | 0.1 | printed | table 5 (numerical example 1) in text.md |
| f_3 | focal length | position 3 | 194.61 | mm | 0.1 | printed | table 5 (numerical example 1) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints -67.214 for R18. With it the focal lengths come out 4 percent too low (69.49,
  113.55 and 186.90 mm). With -69.214 all three printed focal lengths follow within 0.02 mm, and no
  other single digit of the table does that. So R18 is -69.214 here.
- The patent does not print the last distance. It is the paraxial focus, the same at the three
  positions within 0.03 mm.
- Field: the patent prints the full angle for the two ends, 33.4 and 12.7 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
