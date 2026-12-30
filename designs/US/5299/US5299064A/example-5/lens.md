# Zoom lens, 11 elements, 1 to 7.61 mm, f/1.85 to 2.44

- lens: US5299064A/example-5
- source: US5299064A
- example: Example 5 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.61
- f_number: 1.85 to 2.44
- half_field_deg: 29.1 to 4.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 11
elements and 3 aspheric surfaces. The focal length is 1 to 7.61 mm at f/1.85 to 2.44, with a half
field of 29.1 to 4.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 29.1 | 0.22 | 2.37 | 0.65 | 0.51 | 0.145344 |
| 2 | 2.89 | not given | not given | 1.51 | 1.07 | 0.29 | 0.87 | 0.1446623 |
| 3 | 7.61 | 2.44 | 4.2 | 2.27 | 0.31 | 0.67 | 0.49 | 0.1451094 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.764 | 0.1591 | 1.80518 / 25.4 | element 1 |
| 2 | 3.415 | 1.2599 | 1.51633 / 64.2 | element 2 |
| 3 | -9.5968 | 0.0455 | air |  |
| 4 | 2.8931 | 0.6386 | 1.717 / 47.9 | element 3 |
| 5 | 12.0058 | d5 | air |  |
| 6 | 32.162 | 0.1136 | 1.883 / 40.8 | element 4 |
| 7 | 1.1959 | 0.3864 | air |  |
| 8 | -1.3785 | 0.1136 | 1.755 / 52.3 | element 5 |
| 9 | 1.5679 | 0.4091 | 1.84666 / 23.8 | element 6 |
| 10 | -8.4546 | d10 | air |  |
| 11 | infinity | 0.22 | air | stop |
| 12 | 1.4025 | 0.6364 | 1.58313 / 59.4 | element 7, asphere |
| 13 | 32.231 | d13 | air |  |
| 14 | 1.7561 | 0.1136 | 1.84666 / 23.8 | element 8 |
| 15 | 0.9631 | 0.0797 | air |  |
| 16 | 1.1258 | 0.741 | 1.58313 / 59.4 | element 9, asphere |
| 17 | -2.4231 | d17 | air | asphere |
| 18 | -2.4287 | 0.1136 | 1.7552 / 27.5 | element 10 |
| 19 | -8.8317 | 0.4545 | air |  |
| 20 | infinity | 0.9091 | 1.51633 / 64.2 | element 11 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.032707 | -4.08191E-02 | -1.44857E-02 | -5.3892E-03 | -5.40381E-04 |
| 16 | -0.14898 | -2.28095E-02 | -9.71976E-03 | 9.8546E-02 | 2.30539E-03 |
| 17 | 3.09224 | 2.5564E-02 | -7.38614E-02 | 2.85616E-01 | -3.85806E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.02 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 2.89 | mm | 0.02 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 7.61 | mm | 0.02 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
