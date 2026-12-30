# Zoom lens, 6 elements, 5.8 to 22.1 mm, f/2.95 to 4.87

- lens: US7042650B2/example-5
- source: US7042650B2
- example: Example 5 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 22.1
- f_number: 2.95 to 4.87
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens device". It has 6 elements and 5
aspheric surfaces. The focal length is 5.8 to 22.1 mm at f/2.95 to 4.87. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d7 | d9 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.8 | 2.95 | 23.49 | 7.205 | 1 | 2.286 | 1.035794 |
| 2 | 16.7 | 4.29 | 3.594 | 6.196 | 15.349 | 1.182 | 1.029485 |
| 3 | 22.1 | 4.87 | 0.8 | 6.784 | 22.085 | 1.122 | 1.031611 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.547 | 1.2 | 1.4931 / 83.58 | element 1, asphere |
| 2 | 9.725 | d2 | air | asphere |
| 3 | 9.159 | 2.432 | 1.76665 / 49.56 | element 2 |
| 4 | -30.086 | 1 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | -24.422 | 0.8 | 1.84666 / 23.82 | element 3, asphere |
| 7 | 18.027 | d7 | air | asphere |
| 8 | 25.785 | 2.331 | 1.75834 / 50.91 | element 4 |
| 9 | -22.433 | d9 | air |  |
| 10 | 11.255 | 0.8 | 1.75834 / 24.23 | element 5 |
| 11 | 5.259 | 0.307 | air |  |
| 12 | 5.644 | 3.649 | 1.5251 / 56.38 | element 6 |
| 13 | 64.108 | d13 | air | asphere |
| 14 | infinity | 2 | 1.5168 / 64.2 | plate |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.3304E-04 | 1.5726E-05 | -2.1793E-07 | 1.0196E-09 |
| 2 | 0 | -6.0051E-04 | 1.0239E-05 | 2.363E-07 | -6.3119E-09 |
| 6 | 0 | -9.0055E-04 | 7.7029E-05 | -6.4898E-06 | 2.9702E-07 |
| 7 | 0 | -4.9704E-04 | 1.0218E-04 | -8.958E-06 | 3.082E-07 |
| 13 | 0 | 4.0975E-04 | 1.5831E-05 | -1.7176E-06 | 5.8797E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.0232 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 16.7 | mm | 0.0668 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 22.1 | mm | 0.0884 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The printed focal lengths are rounded to 0.1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
