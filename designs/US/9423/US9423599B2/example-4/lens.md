# Zoom lens, 9 elements, 1 to 1.5 mm

- lens: US9423599B2/example-4
- source: US9423599B2
- example: Example 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 9 elements and 2 aspheric surfaces. The focal length is 1 to 1.5 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 151.078 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | d4 | d6 | d8 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | not given | 1.241 | 1.087 | 0.073 | 1.495 | -0.000263 |
| 2 | 1.28 | not given | not given | 0.635 | 1.017 | 0.185 | 1.677 | -0.000139 |
| 3 | 1.5 | not given | not given | 0.357 | 0.91 | 0.291 | 1.777 | -0.00036 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.397 | 0.231 | 1.491 / 57.58 | element 1, asphere |
| 2 | -4.262 | 0.511 | air | asphere |
| 3 | -4.681 | 0.073 | 1.5182 / 58.9 | element 2 |
| 4 | 1.279 | d4 | air |  |
| 5 | 3.434 | 0.219 | 1.8061 / 33.27 | element 3 |
| 6 | -8.099 | d6 | air |  |
| 7 | 1.353 | 0.458 | 1.623 / 58.16 | element 4 |
| 8 | -3.783 | d8 | air |  |
| 9 | -3.371 | 0.051 | 1.7847 / 25.68 | element 5 |
| 10 | 1.121 | 0.018 | air |  |
| 11 | 1.464 | 0.135 | 1.7725 / 49.6 | element 6 |
| 12 | -4.967 | 0.065 | air |  |
| 13 | -1.23 | 0.051 | 1.5317 / 48.84 | element 7 |
| 14 | 1.966 | 0.221 | air |  |
| 15 | -11.791 | 0.118 | 1.623 / 58.16 | element 8 |
| 16 | -1.472 | 0.008 | air |  |
| 17 | 2.83 | 0.144 | 1.623 / 58.16 | element 9 |
| 18 | -2.611 | d18 | air |  |
| 19 | infinity | 0.045 | 1.4875 / 70.23 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.10596 | 4.33173E-01 | -7.86385E-02 | -3.08881E-01 | 3.28402E-01 | -2.69902E-01 | 2.25944E-01 | -1.33723E-01 |
| 2 | 12.7069 | 4.88484E-01 | -4.42258E-01 | 1.11661E+00 | -2.91172E+00 | 5.06696E+00 | -5.6887E+00 | 3.21687E+00 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 1 | 2.23723E-01 | -3.63984E-01 | 2.63322E-01 | -6.99682E-02 | -3.94575E-03 | 3.55665E-03 |
| 2 | 3.35956E-01 | -6.5636E-01 | -1.74142E+00 | 2.65971E+00 | -1.41614E+00 | 2.84312E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 1.28 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 1.5 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Image height 0.554 mm at position 1: no field angle is given for it.
- Image height 0.554 mm at position 2: no field angle is given for it.
- Image height 0.554 mm at position 3: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants, distance to the image, object distance.
