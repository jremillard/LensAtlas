# Zoom lens, 6 elements, 0.48 to 0.47 mm, f/3.68

- lens: US12674971B2/example-3
- source: US12674971B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.48 to 0.47
- f_number: 3.68
- half_field_deg: 65.95 to 67.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Objective optical system for endoscope and
endoscope having same". It has 6 elements and 2 aspheric surfaces. The focal length is 0.48 to 0.47
mm at f/3.68, with a half field of 65.95 to 67.44 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | d4 | d6 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 0.48 | 3.68 | 65.955 | 10 | 0.53 | 1.15 | 0.007409 |
| 2 | 0.47 | 3.68 | 67.445 | 2.65 | 0.73 | 0.95 | 0.008098 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | 1.883 / 40.76 | element 1 |
| 2 | 0.6 | 0.4 | air | conic |
| 3 | infinity | 0.3 | 1.494 / 75.01 |  |
| 4 | infinity | d4 | air |  |
| 5 | -1.506 | 0.45 | 1.8061 / 40.92 | element 2, asphere |
| 6 | -1.511 | d6 | air | asphere |
| 7 | infinity | 0 | air | stop |
| 8 | 3.179 | 0.6 | 1.816 / 46.62 | element 3 |
| 9 | -4.176 | 0.56 | air |  |
| 10 | 1.729 | 1 | 1.57135 / 52.95 | element 4 |
| 11 | -0.995 | 0.3 | 1.92286 / 18.9 | element 5 |
| 12 | infinity | 0.65 | air |  |
| 13 | 1.146 | 0.7 | 1.51633 / 64.14 | element 6 |
| 14 | infinity | 0.35 | 1.5051 / 63.26 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.672 | 0 | 0 | 0 | 0 |
| 5 | 0 | -3.30168E-01 | 1.3694E-01 | -7.41702E-01 | -1.96539E+00 |
| 6 | 0 | -1.40109E-01 | 3.80112E-02 | -2.40209E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.48 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 0.47 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- The two positions are for object distances of 10 mm and 2.65 mm; the patent prints d15 = 0 to the
  image, and the paraxial image used here lies within 0.01 mm of it.
