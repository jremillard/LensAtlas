# Zoom lens, 4 elements, 3.6 to 10.8 mm, f/2.8 to 4.88

- lens: US7227697B2/example-2
- source: US7227697B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.6 to 10.8
- f_number: 2.8 to 4.88
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system, and electronics
incorporating the same". It has 4 elements and 6 aspheric surfaces. The focal length is 3.6 to 10.8
mm at f/2.8 to 4.88, with a half field of 3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d5 | d7 | d11 |
|---|---|---|---|---|---|---|---|
| 1 | 3.6 | 2.8 | 3 | 4.84 | 0.1 | 0.81 | 0.55351 |
| 2 | 6.235 | 3.78 | not given | 2.38 | 0.15 | 3.22 | 0.481124 |
| 3 | 10.8 | 4.88 | not given | 0.21 | 0.53 | 5.01 | 0.458852 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.192 | 0.5 | 1.497 / 81.54 | element 1, asphere |
| 2 | 6.326 | d2 | air | asphere |
| 3 | infinity | -0.01 | air | stop |
| 4 | 2.037 | 1.14 | 1.52542 / 55.78 | element 2, asphere |
| 5 | -3.175 | d5 | air | asphere |
| 6 | 25.28 | 0.85 | 1.60687 / 27.03 | element 3 |
| 7 | 1.808 | d7 | air | asphere |
| 8 | -7.945 | 0.98 | 1.52542 / 55.78 | element 4 |
| 9 | -3.406 | 2.57 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.19483E-03 | 3.77619E-04 | -2.9191E-05 |
| 2 | 0 | 1.32079E-03 | 9.54364E-04 | 6.8833E-05 |
| 4 | -0.921 | 2.8189E-03 | -1.7566E-03 | 0 |
| 5 | 0 | 3.35772E-02 | -1.14423E-02 | 2.01674E-03 |
| 7 | -0.725 | -4.31569E-03 | 2.60664E-02 | -4.78944E-03 |
| 9 | -1.439 | -7.76886E-04 | -6.77723E-04 | 3.26587E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.6 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 6.235 | mm | 0.0249 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 10.8 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
