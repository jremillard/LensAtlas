# Reproduction lens, 9 elements, 33.572 to 198.1 mm, f/7

- lens: US5157552A/embodiment-3
- source: US5157552A
- example: Table 3, Embodiment 3 in text.md
- type: reproduction lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 33.572 to 198.1
- f_number: 7
- magnification: -1.67 to -0.4
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system for a limited
conjugate distance". It has 9 elements with spherical surfaces only. The focal length is 33.572 to
198.1 mm at f/7. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d8 | d12 | d18 |
|---|---|---|---|---|---|---|
| 1 | 198.1 | 41.5156 | 7 | 52.187 | 18 | 30.50435 |
| 2 | 61.089 | 65.4507 | 7 | 12.292 | 33.958 | 30.50442 |
| 3 | 33.572 | 92.0454 | 7 | 1.653 | 18 | 30.50443 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -49.137 | 1.87 | 1.5168 / 64.2 | element 1 |
| 2 | -12.272 | 0.7 | air |  |
| 3 | -12.195 | 2.5 | 1.84666 / 23.82 | element 2 |
| 4 | -23.547 | 1 | air |  |
| 5 | -50.417 | 1.93 | 1.67 / 57.07 | element 3 |
| 6 | -24.133 | 0.1 | air |  |
| 7 | 63.671 | 1.8 | 1.713 / 53.93 | element 4 |
| 8 | -272.371 | d8 | air |  |
| 9 | 126.438 | 2 | 1.7552 / 27.15 | element 5 |
| 10 | -29.829 | 0.5 | air |  |
| 11 | -29.417 | 1 | 1.67003 / 47.15 | element 6 |
| 12 | 20.662 | d12 | air |  |
| 13 | 49.829 | 3 | 1.5168 / 64.2 | element 7 |
| 14 | -85.673 | 0.12 | air |  |
| 15 | 39.994 | 3.7 | 1.5168 / 64.2 | element 8 |
| 16 | -22.776 | 1 | air |  |
| 17 | -23.672 | 1 | 1.84666 / 23.82 | element 9 |
| 18 | -80.11 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 198.1 | mm | 0.792 | printed | Table 3, Embodiment 3 in text.md |
| magnification_1 | magnification | position 1 | -1.67 |  | 0.006 | printed | Table 3 in text.md |
| magnification_2 | magnification | position 2 | -0.67 |  | 0.006 | printed | Table 3 in text.md |
| magnification_3 | magnification | position 3 | -0.4 |  | 0.006 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the object stands in the front focus of the two front lens units together; the
  object distances here are calculated from that. The printed magnifications then come out.
- The aperture number is printed as F_NO = -7.0; it is that of the image side, as entered here it
  only sets the size of the bundle.
- The table was read by an AI from the text of the patent and traced before it was taken.
