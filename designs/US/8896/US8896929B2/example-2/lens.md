# Zoom lens, 13 elements, 1 to 1.8 mm, f/1.61 to 1.89

- lens: US8896929B2/example-2
- source: US8896929B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.8
- f_number: 1.61 to 1.89
- half_field_deg: 25.55 to 14.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 13 elements and 2 aspheric surfaces. The focal length is 1 to 1.8 mm at
f/1.61 to 1.89, with a half field of 25.55 to 14.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d13 | d15 | d22 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.61 | 25.55 | 1.2005 | 1.0076 | 0.2256 | 0.2869 | 0.0102 | 0.00025 |
| 2 | 1.342 | 1.76 | 19.45 | 0.6492 | 0.826 | 0.1457 | 0.6479 | 0.4621 | 0.000258 |
| 3 | 1.8 | 1.89 | 14.65 | 0.2945 | 0.2547 | 0.2263 | 1.1025 | 0.8529 | 0.000265 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0221 | 0.1763 | 1.71299 / 53.87 | element 1 |
| 2 | 1.3133 | 0.2991 | air |  |
| 3 | 2.2259 | 0.1011 | 1.53039 / 55.25 | element 2, asphere |
| 4 | 1.303 | 0.5548 | air | asphere |
| 5 | -3.0992 | 0.0788 | 1.48749 / 70.23 | element 3 |
| 6 | 3.0992 | d6 | air |  |
| 7 | -31.1628 | 0.2523 | 1.834 / 37.16 | element 4 |
| 8 | -4.4861 | 0.0151 | air |  |
| 9 | 3.0715 | 0.203 | 1.834 / 37.16 | element 5 |
| 10 | 24.0709 | d10 | air |  |
| 11 | 2.483 | 0.3946 | 1.51633 / 64.14 | element 6 |
| 12 | -2.483 | 0.0709 | 1.68893 / 31.07 | element 7 |
| 13 | 3.5058 | d13 | air |  |
| 14 | 3.3997 | 0.2526 | 1.834 / 37.16 | element 8 |
| 15 | -4.5295 | d15 | air |  |
| 16 | 1.7595 | 0.0633 | 1.84666 / 23.78 | element 9 |
| 17 | 1.1299 | 0.3127 | air |  |
| 18 | -0.8721 | 0.0662 | 1.84666 / 23.78 | element 10 |
| 19 | 2.3465 | 0.4042 | 1.62041 / 60.29 | element 11 |
| 20 | -1.3349 | 0.0101 | air |  |
| 21 | 10.0107 | 0.3257 | 1.80518 / 25.42 | element 12 |
| 22 | -2.2438 | d22 | air |  |
| 23 | 3.7228 | 0.3154 | 1.6779 / 55.34 | element 13 |
| 24 | -4.7154 | 0.5131 | air |  |
| 25 | infinity | 1.2126 | 1.51633 / 64.14 |  |
| 26 | infinity | 0 | air |  |
| 27 | infinity | 0.1617 | 1.45858 / 67.6 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1.85967 | 1.47046E-03 | 1.52715E-02 | -5.6539E-04 | 3.76739E-04 |
| 4 | 0.01161 | -1.23694E-02 | 1.52645E-02 | 6.00972E-03 | -1.92719E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.424 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 1.342 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.424 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 1.8 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.424 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
