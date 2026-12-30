# Zoom lens, 15 elements, 1 to 7.6 mm, f/1.6 to 2.4

- lens: US4892397A/example-1
- source: US4892397A
- example: Example 1 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 1.6 to 2.4
- half_field_deg: 25.4 to 3.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Photographic lens having ghost image
prevented from appearing". It has 15 elements with spherical surfaces only. The focal length is 1 to
7.6 mm at f/1.6 to 2.4, with a half field of 25.4 to 3.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.6 | 25.4 | 0.11 | 2.45 | 0.29 | 1.003632 |
| 2 | 2.7 | not given | not given | 1.58 | 0.58 | 0.69 | 1.010918 |
| 3 | 7.6 | 2.4 | 3.55 | 2.43 | 0.33 | 0.09 | 1.044778 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.79 | 0.16 | 1.80518 / 25.4 | element 1 |
| 2 | 3.7 | 0.6 | 1.60311 / 60.7 | element 2 |
| 3 | -9.15 | 0.02 | air |  |
| 4 | 3.01 | 0.34 | 1.6968 / 55.5 | element 3 |
| 5 | 8.14 | d5 | air |  |
| 6 | 17.97 | 0.08 | 1.7725 / 49.6 | element 4 |
| 7 | 1.24 | 0.33 | air |  |
| 8 | -1.52 | 0.08 | 1.6968 / 55.5 | element 5 |
| 9 | 1.52 | 0.22 | 1.84666 / 23.9 | element 6 |
| 10 | -41.16 | d10 | air |  |
| 11 | -2.61 | 0.09 | 1.6968 / 55.5 | element 7 |
| 12 | -24.21 | d12 | air |  |
| 13 | 12.52 | 0.39 | 1.60311 / 60.7 | element 8 |
| 14 | -2.05 | 0.08 | air |  |
| 15 | infinity | 0.17 | air | stop |
| 16 | 3.01 | 0.37 | 1.60311 / 60.7 | element 9 |
| 17 | -6.62 | 0.16 | air |  |
| 18 | -2.16 | 0.12 | 1.80518 / 25.4 | element 10 |
| 19 | -36.61 | 0.01 | air |  |
| 20 | 2.5 | 0.42 | 1.58267 / 46.4 | element 11 |
| 21 | -5.6 | 1.4 | air |  |
| 22 | -290.77 | 0.08 | 1.834 / 37.2 | element 12 |
| 23 | 1.44 | 0.12 | air |  |
| 24 | 6.47 | 0.2 | 1.49831 / 65 | element 13 |
| 25 | -2.51 | 0.01 | air |  |
| 26 | 1.52 | 0.31 | 1.56384 / 60.7 | element 14 |
| 27 | -11.5 | 0.42 | air |  |
| 28 | infinity | 0.32 | 1.51633 / 64.1 | element 15 |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 2.7 | mm | 0.0108 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.0304 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 2.6889). All
  radii and spaces are printed with two decimals only, which explains a difference of this size.
- The radius of surface 22 is printed as 290.77 without a sign. With a plus sign the focal length is
  0.989 instead of 1.00; surface 22 of Example 2 is negative.
- The table was read by an AI from the text of the patent and traced before it was taken.
