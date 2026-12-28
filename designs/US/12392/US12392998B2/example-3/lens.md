# Wide-angle lens, 4 elements, 0.584 mm, f/2.88

- lens: US12392998B2/example-3
- source: US12392998B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.584
- f_number: 2.88
- half_field_deg: 58.99
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus". It has 4 elements and 4 aspheric surfaces. The focal length is 0.584 mm at f/2.88, with
a half field of 58.99 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.99 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.24 | 1.5168 / 64.2 |  |
| 2 | infinity | 0.2 | 1.5229 / 50.3 | element 1 |
| 3 | 0.2609 | 0.35 | air | asphere |
| 4 | 0.3186 | 0.363 | 1.5229 / 50.3 | element 2, asphere |
| 5 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 6 | infinity | 0.147 | air | stop |
| 7 | 0.5939 | 0.05 | 1.63 / 24 | element 3, asphere |
| 8 | 0.3208 | 0.424 | 1.5229 / 50.3 | element 4, asphere |
| 9 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -1.73945 | 2.55076E+00 | -1.55852E+01 | 5.63286E+01 | -2.01179E+02 | 4.31905E+02 | -3.57624E+02 |
| 4 | -3.1935 | 8.26777E+00 | -8.19479E+01 | 7.54371E+02 | -5.09583E+03 | 1.78101E+04 | -2.44071E+04 |
| 7 | -23.1968 | 6.57776E+00 | -9.94286E+01 | 7.52174E+02 | -2.79487E+03 | 4.3691E+03 | -1.41223E+03 |
| 8 | -1.07182 | 7.01018E+00 | -1.29129E+02 | 7.83284E+02 | -2.07389E+03 | 1.99522E+03 | 5.96501E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.584 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 58.99 deg | 0.82 | mm | 0.0164 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
