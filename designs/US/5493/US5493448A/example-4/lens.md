# Zoom lens of plastic for a compact camera, 6 elements, 37 to 77 mm, f/4.6 to 6.8

- lens: US5493448A/example-4
- source: US5493448A
- example: Example 4 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 37 to 77
- f_number: 4.6 to 6.8
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom lens having weak front lens group". It
has 6 elements and 5 aspheric surfaces. The focal length is 37 to 77 mm at f/4.6 to 6.8. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d9 | d13 |
|---|---|---|---|---|
| 1 | 37 | 4.6 | 9.83 | 14.2798 |
| 2 | 55 | 6.4 | 3.87 | 35.10265 |
| 3 | 77 | 6.8 | 0.37 | 60.57895 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.2 | 1.7 | 1.5949 / 30.7 | element 1, asphere |
| 2 | -20.62 | 1.2 | air | asphere |
| 3 | infinity | 5.44 | air | stop |
| 4 | -21.97 | 1.38 | 1.5949 / 30.7 | element 2, asphere |
| 5 | 66.89 | 0.02 | air |  |
| 6 | 71.02 | 3.3 | 1.4938 / 56.9 | element 3 |
| 7 | -17.6 | 0.1 | air |  |
| 8 | 71.02 | 3.3 | 1.4938 / 56.9 | element 4 |
| 9 | -17.6 | d9 | air |  |
| 10 | -32.76 | 3.39 | 1.5949 / 30.7 | element 5 |
| 11 | -14.05 | 2.65 | air | asphere |
| 12 | -10.12 | 3 | 1.5387 / 40.2 | element 6, asphere |
| 13 | 54.77 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -7.379E-05 | 2.331E-06 | -2.573E-08 | -1.012E-10 | 1.198E-11 | -1.005E-13 |
| 2 | 0 | -2.041E-05 | 3.435E-06 | -9.674E-08 | 2.771E-09 | -5.493E-11 | 5.71E-13 |
| 4 | 0 | -1.814E-05 | 2.117E-07 | -1.381E-08 | 1.838E-10 | -9.057E-12 | 1.396E-13 |
| 11 | -1 | 9.443E-06 | 9.63E-08 | -8.402E-09 | 1.818E-11 | 7.571E-13 | -4.016E-15 |
| 12 | -1 | 2.147E-05 | 3.209E-07 | -1.556E-08 | 2.916E-13 | 1.723E-12 | -8.507E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37 | mm | 0.148 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 77 | mm | 0.308 | printed | Example 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 14 | mm | 0.35 | printed | Example 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 35 | mm | 0.35 | printed | Example 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 61 | mm | 0.46 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constants of -1 are printed for R_7 and R_8, which have no aspheric terms. Used here: on
  R_10 and R_11 (surfaces 11 and 12), as in examples 2, 3 and 7. There the light on the axis is
  sharp; as printed the edge ray misses by up to 14 mm.
- The first element is nearly without power and corrects the picture. All elements are plastic.
- The table was read by an AI from the text of the patent and traced before it was taken.
