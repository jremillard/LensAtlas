# Zoom lens, 12 elements, 28.95 to 76.8 mm, f/4.5 to 3.5

- lens: US5229886A/example-2
- source: US5229886A
- example: Example 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.95 to 76.8
- f_number: 4.5 to 3.5
- half_field_deg: 15.7 to 36.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements and 1 aspheric
surface. The focal length is 28.95 to 76.8 mm at f/4.5 to 3.5, with a half field of 15.7 to 36.65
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
| 1 | 76.8 | 4.5 | 15.7 | 1.46 | 19.72 | 1.8 | 20 | 39.96384 |
| 2 | 49.69 | not given | not given | 13.21 | 10.15 | 11.38 | 10.42 | 39.64255 |
| 3 | 28.95 | 3.5 | 36.65 | 38.47 | 2.26 | 19.26 | 2.54 | 39.4684 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.09 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 25.76 | 6.81 | air |  |
| 3 | -456.58 | 1.6 | 1.7725 / 49.6 | element 2 |
| 4 | 46.73 | 0.1 | air |  |
| 5 | 34.26 | 3.9 | 1.80518 / 25.4 | element 3 |
| 6 | 81.9 | d6 | air |  |
| 7 | 61.74 | 1.5 | 1.80518 / 25.4 | element 4 |
| 8 | 24.3 | 0.12 | air |  |
| 9 | 25.04 | 4 | 1.6968 / 55.5 | element 5 |
| 10 | -119.88 | 0.1 | air |  |
| 11 | 37.25 | 3.15 | 1.6968 / 55.5 | element 6 |
| 12 | -239.59 | d12 | air |  |
| 13 | infinity | 1.75 | air |  |
| 14 | -53.76 | 2.1 | 1.80518 / 25.4 | element 7 |
| 15 | -27.21 | 1.3 | 1.60311 / 60.7 | element 8 |
| 16 | 41.94 | d16 | air |  |
| 17 | 133.79 | 1.3 | 1.80518 / 25.4 | element 9 |
| 18 | 37.73 | 0.42 | air |  |
| 19 | 48.38 | 4.5 | 1.58313 / 59.4 | element 10 |
| 20 | -37 | d20 | air | asphere |
| 21 | 138.52 | 5.2 | 1.65844 / 50.9 | element 11 |
| 22 | -30.71 | 1.3 | 1.56732 / 42.8 | element 12 |
| 23 | 107.87 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | 3.269E-06 | -1.442E-09 | 1.123E-10 | -5.009E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76.8 | mm | 0.307 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 49.69 | mm | 0.199 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 28.95 | mm | 0.116 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
