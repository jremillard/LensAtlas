# Zoom lens with wide-angle attachment, 22 elements, 5.597 mm, f/1.4

- lens: US4518227A/example-23-attachment-and-zoom-lens
- source: US4518227A
- example: Example 23 in text.md
- type: zoom lens with wide-angle attachment
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.597
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens with wide-angle attachment by ? from the patent "Method of widening the angular field of
a photographic objective lens". It has 22 elements with spherical surfaces only. The focal length is
5.597 mm at f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 17. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -200 | 2 | 1.60311 / 60.7 | element 1 |
| 2 | 162.86 | 9.441 | air |  |
| 3 | 131.918 | 1.72 | 1.80518 / 25.4 | element 2 |
| 4 | 55.365 | 8.5 | 1.64 / 60.2 | element 3 |
| 5 | -198.061 | 0.1 | air |  |
| 6 | 43.354 | 5 | 1.64 / 60.2 | element 4 |
| 7 | 94.875 | 1.038 | air |  |
| 8 | 104.043 | 0.7 | 1.713 / 54 | element 5 |
| 9 | 19.844 | 3.2 | air |  |
| 10 | -38.74 | 0.7 | 1.7725 / 49.6 | element 6 |
| 11 | 36.985 | 2.3 | air |  |
| 12 | -101.786 | 0.7 | 1.72342 / 38 | element 7 |
| 13 | 16.543 | 4.5 | 1.7847 / 26.2 | element 8 |
| 14 | -72.304 | 41.535 | air |  |
| 15 | -27.427 | 0.6 | 1.7859 / 44.2 | element 9 |
| 16 | 24.284 | 2.5 | 1.7552 / 27.5 | element 10 |
| 17 | -199.487 | 3.424 | air |  |
| 18 | -319.952 | 0.6 | 1.69895 / 30.1 | element 11 |
| 19 | 276.454 | 2.5 | 1.6968 / 55.7 | element 12 |
| 20 | -33.288 | 0.1 | air |  |
| 21 | 224.854 | 1.5 | 1.64 / 60.2 | element 13 |
| 22 | -59.96 | 0.7 | air |  |
| 23 | infinity | 11 | 1.63854 / 55.4 | element 14 |
| 24 | infinity | 5.5 | air |  |
| 25 | 21.7 | 3.15 | 1.757 / 47.9 | element 15 |
| 26 | 65.65 | 0.1 | air |  |
| 27 | 11.5 | 3.88 | 1.713 / 54 | element 16 |
| 28 | 36 | 1.59 | 1.80518 / 25.4 | element 17 |
| 29 | 8.13 | 6.29 | air |  |
| 30 | -13.8 | 1.72 | 1.7847 / 26.2 | element 18 |
| 31 | 49.46 | 3.9 | 1.6779 / 53.3 | element 19 |
| 32 | -18.866 | 1.76 | air |  |
| 33 | 137.39 | 2.36 | 1.66446 / 35.8 | element 20 |
| 34 | -31.92 | 0.1 | air |  |
| 35 | 21.42 | 1.8 | 1.5927 / 35.6 | element 21 |
| 36 | 1051.429 | 1.2 | air |  |
| 37 | infinity | 6.8 | 1.63854 / 55.4 | element 22 |
| 38 | infinity | 8.496864 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.597 | mm | 0.035 | printed | Example 23 in text.md |
| fg1 | focal length of the attachment, surfaces 1 and 2 |  | -148.534 | mm | 0.03 | printed | Example 23 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A single negative lens (surfaces 1 and 2) stands in front of the zoom lens of table 3. The zoom
  lens is at its short end and is focused on the close virtual image by moving its third group: D_12
  is 41.535 and D_15 is 3.424. So the whole sees far objects at a shorter focal length.
- The surfaces of the zoom lens have numbers higher by two than in table 3.
- The table was read by an AI from the text of the patent and traced before it was taken.
