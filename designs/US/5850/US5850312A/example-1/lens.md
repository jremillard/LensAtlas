# Zoom lens, 5 elements, 39.2 to 87.1 mm, f/4.66 to 8.28

- lens: US5850312A/example-1
- source: US5850312A
- example: Example 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.2 to 87.1
- f_number: 4.66 to 8.28
- half_field_deg: 28.2 to 13.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Three-unit zoom lens". It has 5 elements
and 2 aspheric surfaces. The focal length is 39.2 to 87.1 mm at f/4.66 to 8.28, with a half field of
28.2 to 13.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d10 |
|---|---|---|---|---|---|---|
| 1 | 39.2 | 4.66 | 28.2 | 5 | 14.02 | 9.508095 |
| 2 | 58.6 | 6.21 | 20 | 4.75 | 7.21 | 28.124584 |
| 3 | 87.1 | 8.28 | 13.85 | 4.13 | 2.7 | 55.489176 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.421 | 3 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 24.549 | d2 | air |  |
| 3 | 157.868 | 1.5 | 1.834 / 37.16 | element 2 |
| 4 | 13.665 | 9.98 | 1.6968 / 55.52 | element 3 |
| 5 | -17.59 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -29.859 | 3 | 1.57501 / 41.49 | element 4 |
| 8 | -16.275 | 3.66 | air |  |
| 9 | -13.043 | 1.8 | 1.72916 / 54.68 | element 5, asphere |
| 10 | -640.387 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.7546 | -4.9968E-05 | -2.8262E-07 | -1.2628E-09 | -4.7657E-12 |
| 9 | -0.7591 | -1.9743E-05 | 5.5883E-09 | -1.2032E-09 | 5.9178E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.2 | mm | 0.157 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 58.6 | mm | 0.234 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 87.1 | mm | 0.348 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.51 | mm | 0.05 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.13 | mm | 0.113 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.49 | mm | 0.222 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- A space in the table of the zoom positions is printed as 47500. It is 4.7500, which gives the
  printed focal length and back focus.
