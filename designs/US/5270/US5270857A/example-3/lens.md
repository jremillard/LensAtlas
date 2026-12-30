# Zoom lens, 10 elements, 36 to 77.4 mm, f/3.5 to 6.5

- lens: US5270857A/example-3
- source: US5270857A
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 77.4
- f_number: 3.5 to 6.5
- half_field_deg: 31.7 to 15.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system for stabilizing an image". It
has 10 elements and 2 aspheric surfaces. The focal length is 36 to 77.4 mm at f/3.5 to 6.5, with a
half field of 31.7 to 15.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d15 | d21 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.5 | 31.7 | 22.8 | 5.66 | 21.827929 |
| 2 | 59.5 | not given | not given | 8.5 | 2.16 | 41.853874 |
| 3 | 77.4 | 6.5 | 15.15 | 0.8 | 3.08 | 49.792456 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -243.21 | 1.7 | 1.69680 / 43.8 | element 1 |
| 2 | 19.9 | 3.32 | air |  |
| 3 | 23.23 | 3.8 | 1.72825 / 28.5 | element 2, asphere |
| 4 | 53.57 | d4 | air |  |
| 5 | 32.31 | 2.3 | 1.69680 / 55.5 | element 3 |
| 6 | 1136.87 | 0.15 | air |  |
| 7 | 19.03 | 2 | 1.60311 / 60.7 | element 4 |
| 8 | 61.28 | 0.15 | air |  |
| 9 | 23.21 | 2.5 | 1.60311 / 60.7 | element 5 |
| 10 | 85.18 | 0.5 | air |  |
| 11 | -150.19 | 2.6 | 1.74077 / 27.8 | element 6 |
| 12 | 13.84 | 1.13 | air |  |
| 13 | 60.26 | 3.5 | 1.66446 / 38.3 | element 7 |
| 14 | -34.75 | 1.2 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | -123.24 | 2.5 | 1.59270 / 35.3 | element 8 |
| 17 | -16.14 | 1.61 | air |  |
| 18 | -13.41 | 1 | 1.88300 / 40.8 | element 9 |
| 19 | 130.43 | 0.78 | air |  |
| 20 | -51.31 | 2.5 | 1.59270 / 32.8 | element 10, asphere |
| 21 | -21.99 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -6.91E-09 | -1.673E-08 | 3.808E-11 |
| 20 | 0 | 1.505E-05 | 8.823E-08 | -9.685E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 59.5 | mm | 0.238 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 77.4 | mm | 0.31 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The patent prints 2 omega = 30.3 to 63.4 degrees beside f = 36 to 77.4. The larger angle belongs
  to the short focal length: 36 mm and 31.7 degrees give an image height of 22 mm, 77.4 mm and 15.15
  degrees give 21 mm.
