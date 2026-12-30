# Television zoom lens with two beam splitters, II, f/1.4

- lens: US4200358A/example-ii
- source: US4200358A
- example: EXAMPLE II in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.5
- f_number: 1.4
- half_field_deg: 28 to 3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide-angle type zoom lens". It has 17
elements with spherical surfaces only. The focal length is 1 to 9.5 mm at f/1.4, with a half field
of 28 to 3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d35 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 28 | 0.1459 | 5.0751 | 0.3632 | 1.35222 |
| 2 | 3.3456 | 1.4 | not given | 3.2813 | 1.2755 | 1.0274 | 1.352259 |
| 3 | 9.5 | 1.4 | 3 | 4.6751 | 0.546 | 0.3632 | 1.352112 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2986 | 1.80518 / 25.4 | element 1 |
| 2 | 9.6276 | 1.2691 | 1.60311 / 61 | element 2 |
| 3 | -29.7967 | 0.0224 | air |  |
| 4 | 21.7056 | 0.6719 | 1.6935 / 53.2 | element 3 |
| 5 | -54.4699 | 0.0224 | air |  |
| 6 | 5.7892 | 0.9704 | 1.6935 / 53.2 | element 4 |
| 7 | 15.9189 | d7 | air |  |
| 8 | 6.5665 | 0.1493 | 1.7725 / 49.6 | element 5 |
| 9 | 1.8067 | 0.6719 | air |  |
| 10 | -2.673 | 0.1493 | 1.713 / 53.9 | element 6 |
| 11 | 2.2232 | 0.5226 | 1.80518 / 25.4 | element 7 |
| 12 | 31.5507 | d12 | air |  |
| 13 | -3.848 | 0.1493 | 1.7725 / 49.6 | element 8 |
| 14 | 10.2036 | 0.2986 | 1.80518 / 25.4 | element 9 |
| 15 | -35.3124 | d15 | air |  |
| 16 | 32.8391 | 0.418 | 1.60311 / 61 | element 10 |
| 17 | -6.2361 | 0.0149 | air |  |
| 18 | 4.8319 | 0.418 | 1.60311 / 61 | element 11 |
| 19 | 272.2644 | 0.1493 | air |  |
| 20 | infinity | 1.6423 | 1.51633 / 64.1 | beam splitter |
| 21 | infinity | 0.9257 | air |  |
| 22 | 5.2951 | 0.4628 | 1.60311 / 61 | element 12 |
| 23 | -12.1817 | 0.0224 | air |  |
| 24 | 4.0138 | 0.418 | 1.60311 / 61 | element 13 |
| 25 | 51.7578 | 0.2086 | air |  |
| 26 | -3.9179 | 0.1642 | 1.80518 / 25.4 | element 14 |
| 27 | 8.8859 | 1.5784 | air |  |
| 28 | -19.0651 | 0.4479 | 1.713 / 53.2 | element 15 |
| 29 | -2.7638 | 0.0224 | air |  |
| 30 | 2.9272 | 0.4778 | 1.63636 / 35.4 | element 16 |
| 31 | -3.8049 | 0.0269 | air |  |
| 32 | -3.2541 | 0.1493 | 1.80518 / 25.4 | element 17 |
| 33 | 7.6137 | 0.1941 | air |  |
| 34 | infinity | 1.0152 | 1.63854 / 55.4 | beam splitter |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.14 | printed | EXAMPLE II in text.md |
| f_2 | focal length | position 2 | 3.3456 | mm | 0.14 | printed | EXAMPLE II in text.md |
| f_3 | focal length | position 3 | 9.5 | mm | 0.14 | printed | EXAMPLE II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths are all 1.4 % shorter than printed. The image stays in place, so the
  misprint, if there is one, lies behind surface 16. No single change solves it, so everything is
  kept as printed.
- All lengths are for a shortest focal length of 1.
- The text places the diaphragm between surfaces 15 and 16, without a distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
