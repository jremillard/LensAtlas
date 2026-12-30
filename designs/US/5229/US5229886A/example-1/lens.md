# Zoom lens, 12 elements, 29.09 to 76.8 mm, f/4.5 to 3.5

- lens: US5229886A/example-1
- source: US5229886A
- example: Example 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.09 to 76.8
- f_number: 4.5 to 3.5
- half_field_deg: 15.7 to 36.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements and 1 aspheric
surface. The focal length is 29.09 to 76.8 mm at f/4.5 to 3.5, with a half field of 15.7 to 36.65
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 76.8 | 4.5 | 15.7 | 1.21 | 19.7 | 1.72 | 20 | 39.54065 |
| 2 | 49.85 | not given | not given | 12.96 | 10.12 | 11.3 | 10.42 | 39.52869 |
| 3 | 29.09 | 3.5 | 36.65 | 38.22 | 2.24 | 19.18 | 2.54 | 39.50279 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.09 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 25.14 | 6.81 | air |  |
| 3 | -322.19 | 1.6 | 1.7725 / 49.6 | element 2 |
| 4 | 49.12 | 0.1 | air |  |
| 5 | 34.66 | 3.9 | 1.80518 / 25.4 | element 3 |
| 6 | 89.23 | d6 | air |  |
| 7 | 61.74 | 1.5 | 1.84666 / 23.8 | element 4 |
| 8 | 26.1 | 0.07 | air |  |
| 9 | 26.9 | 4 | 1.6968 / 55.5 | element 5 |
| 10 | -104.36 | 0.1 | air |  |
| 11 | 36.87 | 3.15 | 1.6968 / 55.5 | element 6 |
| 12 | -277.3 | d12 | air |  |
| 13 | infinity | 1.75 | air |  |
| 14 | -53.76 | 2.1 | 1.80518 / 25.4 | element 7 |
| 15 | -27 | 1.3 | 1.60311 / 60.7 | element 8 |
| 16 | 41.77 | d16 | air |  |
| 17 | 133.79 | 1.3 | 1.80518 / 25.4 | element 9 |
| 18 | 38.38 | 0.42 | air |  |
| 19 | 51.77 | 4.5 | 1.58313 / 59.4 | element 10 |
| 20 | -36.06 | d20 | air | asphere |
| 21 | 138.52 | 5.2 | 1.65844 / 50.9 | element 11 |
| 22 | -28.77 | 1.3 | 1.56732 / 42.8 | element 12 |
| 23 | 99.83 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | 3.269E-06 | -1.442E-09 | 1.23E-10 | -5.009E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.8 | mm | 0.307 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 49.85 | mm | 0.199 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 29.09 | mm | 0.116 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
