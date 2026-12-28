# Lens with several focus positions, 6 elements, 0.48 mm, f/3.67

- lens: US12674971B2/example-4
- source: US12674971B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: lens with several focus positions
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.48
- f_number: 3.67
- half_field_deg: 62.01
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by OLYMPUS CORPORATION from the patent "Objective optical system
for endoscope and endoscope having same". It has 6 elements and 3 aspheric surfaces. The focal
length is 0.48 mm at f/3.67, with a half field of 62.01 degrees. The table gives 2 positions.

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
| 1 | 0.48 | 3.67 | 62.005 | 13 | 0.45 | 1.28 | 0.002031 |
| 2 | 0.48 | 3.67 | 62.005 | 2.7 | 0.65 | 1.08 | 0.01144 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | 1.883 / 40.76 | element 1 |
| 2 | 0.532 | 0.42 | air | asphere |
| 3 | infinity | 0.3 | 1.494 / 75.01 |  |
| 4 | infinity | d4 | air |  |
| 5 | -17.674 | 0.45 | 1.8061 / 40.92 | element 2, asphere |
| 6 | -6.158 | d6 | air | asphere |
| 7 | infinity | 0 | air | stop |
| 8 | 3.635 | 0.5 | 1.834 / 37.16 | element 3 |
| 9 | -3.277 | 0.56 | air |  |
| 10 | 1.378 | 0.95 | 1.43875 / 94.66 | element 4 |
| 11 | -1.092 | 0.3 | 1.95906 / 17.47 | element 5 |
| 12 | -6.368 | 0.8 | air |  |
| 13 | 1.319 | 0.7 | 1.51633 / 64.14 | element 6 |
| 14 | infinity | 0.35 | 1.5051 / 63.26 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -3.372 | 1.6463E+00 | -2.92809E+00 | 3.44475E+00 | 0 | 0 |
| 5 | 0 | -2.58176E-01 | 3.60095E-01 | -3.91154E+00 | 1.57092E+01 | -1.5797E+01 |
| 6 | 0 | -1.09866E-01 | -4.34314E-01 | 1.26895E+00 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.48 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 0.48 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants,
  distance to the image, object distance.
- The two positions are for object distances of 13 mm and 2.7 mm; the patent prints d15 = 0 to the
  image, and the paraxial image used here lies within 0.02 mm of it.
