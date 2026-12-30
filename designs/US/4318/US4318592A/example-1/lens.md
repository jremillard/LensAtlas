# Zoom lens, 16 elements, 15.208 to 149.27 mm

- lens: US4318592A/example-1
- source: US4318592A
- example: TABLE 1 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 15.208 to 149.27
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Lens system with attachment lens removably
attached". It has 16 elements with spherical surfaces only. The focal length is 15.208 to 149.27 mm.
The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 15. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d6 | d11 | d14 | d27 |
|---|---|---|---|---|---|
| 1 | 15.208 | 0.8281 | 63.25296 | 4 | 65.60315 |
| 2 | 149.27 | 60.5778 | 3.488 | 4.0152 | 65.60322 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 172.36 | 4 | 1.80518 / 25.4 | element 1 |
| 2 | 77.73 | 1.2 | air |  |
| 3 | 78.879 | 17 | 1.60311 / 60.7 | element 2 |
| 4 | -350.23 | 0.2 | air |  |
| 5 | 74.783 | 10.25 | 1.60311 / 60.7 | element 3 |
| 6 | 280.66 | d6 | air |  |
| 7 | 138.98 | 1.5 | 1.713 / 53.9 | element 4 |
| 8 | 25.29 | 8.42 | air |  |
| 9 | -35.701 | 1.5 | 1.713 / 53.9 | element 5 |
| 10 | 27.166 | 5 | 1.80518 / 25.4 | element 6 |
| 11 | 235.35 | d11 | air |  |
| 12 | -38.579 | 1.25 | 1.7725 / 49.6 | element 7 |
| 13 | 50.59 | 4 | 1.80518 / 25.4 | element 8 |
| 14 | -1267.41 | d14 | air |  |
| 15 | -273.23 | 6.28 | 1.51118 / 51 | element 9 |
| 16 | -33.315 | 0.3 | air |  |
| 17 | 117.91 | 8.86 | 1.48749 / 70.1 | element 10 |
| 18 | -29.991 | 1.4 | 1.8061 / 40.9 | element 11 |
| 19 | -97.225 | 47.32 | air |  |
| 20 | 114.74 | 7.7 | 1.48749 / 70.1 | element 12 |
| 21 | -104.96 | 2 | air |  |
| 22 | 80.589 | 1.8 | 1.7859 / 44.2 | element 13 |
| 23 | 41.325 | 10.35 | 1.51633 / 64.1 | element 14 |
| 24 | -230.46 | 1.79 | air |  |
| 25 | 73.398 | 1.6 | 1.7552 / 27.5 | element 15 |
| 26 | 33.878 | 8.84 | 1.51118 / 51 | element 16 |
| 27 | 4453.8 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.208 | mm | 0.0608 | printed | TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space D14 at the long end is printed as 4.5152. Used here: 4.0152. With it the three spaces
  add up to 68.081 as at the wide end, and the image stays at 65.603; with 4.5152 it moves by 0.84
  mm.
- The expected focal length 15.208 is that of the thin-lens predesign. The text gives the range as
  15 to 150 mm.
- The space behind surface 19 takes the attachment lenses of the same patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
