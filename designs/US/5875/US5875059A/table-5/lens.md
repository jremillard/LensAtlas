# Zoom lens for a small image sensor, 6 elements, 5.15 to 8.51 mm

- lens: US5875059A/table-5
- source: US5875059A
- example: Table 5A in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.15 to 8.51
- f_number: 4.01 to 5.29
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Variable focal length lens system having a
divergent front lens unit". It has 4 elements and 3 aspheric surfaces. The focal length is 5.15 to
8.51 mm at f/4.01 to 5.29. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 5.15 | 4.01 | not given | 6.341 | 2.356 | 1.05047 |
| 2 | 8.51 | 5.29 | not given | 2.617 | 6.08 | 0.9553846 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.0112 | 1.4 | 1.62 / 60.3 | element 1, asphere |
| 2 | 3.587 | d2 | air |  |
| 3 | 10.6202 | 1.63 | 1.8 / 46.5 | element 2, asphere |
| 4 | -10.6202 | 2.291 | air | asphere |
| 5 | infinity | 1 | air | stop |
| 6 | 48.824 | 1 | 1.85 / 28.8 | element 3 |
| 7 | 4.709 | 0.098 | air |  |
| 8 | 6.0195 | 2.592 | 1.62 / 53.2 | element 4 |
| 9 | -6.0195 | d9 | air |  |
| 10 | infinity | 3.02 | 1.54 / 70.1 | plate |
| 11 | infinity | 0.729 | air |  |
| 12 | infinity | 0.762 | 1.53 / 61.3 | plate |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.45E-04 | -1.225E-05 | 6.7E-07 | 0 |
| 3 | 0 | 1.5781E-04 | -2.885E-04 | 1.032E-04 | -1.173E-05 |
| 4 | 0 | -1.5781E-04 | 2.885E-04 | -1.032E-04 | 1.173E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | Table 5A in text.md |
| f_2 | focal length | position 2 | 8.51 | mm | 0.034 | printed | Table 5A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices of refraction with two decimals only. Because of this the calculated
  focal lengths are up to 2 percent off the printed ones.
- The two plates behind the lenses are parts of the camera with an image sensor.
- The table prints curvatures C = 1/radius for the aspheric surfaces.
- The table prints C = -0.9416 for S4. The text says that S3 and S4 are the same surface seen from
  two sides, so -0.09416 is used, and for E of S3 -0.2885E-03, the negative of S4 (the table prints
  0.1919266E-04, the number of table 4).
- The table was read by an AI from the text of the patent and traced before it was taken.
