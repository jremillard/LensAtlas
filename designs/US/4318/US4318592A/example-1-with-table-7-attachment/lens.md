# Zoom lens with attachment, 22 elements, 37.599 to 367.08 mm

- lens: US4318592A/example-1-with-table-7-attachment
- source: US4318592A
- example: TABLE 7 in TABLE 1 in text.md
- type: zoom lens with attachment
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 37.599 to 367.08
- wavelength_um: 0.5876
- reading: AI

## Description

A television zoom lens by Canon with an attachment that is put into an air space in the middle of
the rear group. It makes the focal length 2.5 times longer and leaves the image in its place.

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

| position | focal length | d6 | d11 | d14 | d37 |
|---|---|---|---|---|---|
| 1 | 37.599 | 0.8281 | 63.25296 | 4 | 65.61025 |
| 2 | 367.08 | 60.5778 | 3.488 | 4.0152 | 65.61071 |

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
| 19 | -97.225 | 0.8 | air |  |
| 20 | 194.76 | 6.31 | 1.62041 / 60.3 | element 12 |
| 21 | -51.823 | 0.3 | air |  |
| 22 | 29.473 | 8.29 | 1.62041 / 60.3 | element 13 |
| 23 | -145.28 | 1.4 | 1.80518 / 25.4 | element 14 |
| 24 | 41.081 | 1.1 | air |  |
| 25 | 15.479 | 6.23 | 1.804 / 46.6 | element 15 |
| 26 | 11.662 | 8.92 | air |  |
| 27 | -50.87 | 0.8 | 1.7725 / 49.6 | element 16 |
| 28 | 15.72 | 4.08 | 1.7552 / 27.5 | element 17 |
| 29 | 55.266 | 9.09 | air |  |
| 30 | 114.74 | 7.7 | 1.48749 / 70.1 | element 18 |
| 31 | -104.96 | 2 | air |  |
| 32 | 80.589 | 1.8 | 1.7859 / 44.2 | element 19 |
| 33 | 41.325 | 10.35 | 1.51633 / 64.1 | element 20 |
| 34 | -230.46 | 1.79 | air |  |
| 35 | 73.398 | 1.6 | 1.7552 / 27.5 | element 21 |
| 36 | 33.878 | 8.84 | 1.51118 / 51 | element 22 |
| 37 | 4453.8 | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.599 | mm | 0.15 | printed | TABLE 7 in TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space D14 at the long end is printed as 4.5152. Used here: 4.0152. With it the three spaces
  add up to 68.081 as at the wide end, and the image stays at 65.603; with 4.5152 it moves by 0.84
  mm.
- Surfaces 20 to 29 are the attachment of table 7. It stands in the space of 47.32 mm behind surface
  19 of the zoom lens in table 1.
- The expected focal length is that of the thin-lens predesign. The magnification is 2.5 times.
- The table was read by an AI from the text of the patent and traced before it was taken.
