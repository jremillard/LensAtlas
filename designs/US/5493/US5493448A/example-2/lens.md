# Zoom lens of plastic for a compact camera, 6 elements, 36 to 77 mm, f/4.4 to 6.8

- lens: US5493448A/example-2
- source: US5493448A
- example: Example 2 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 77
- f_number: 4.4 to 6.8
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom lens having weak front lens group". It
has 6 elements and 5 aspheric surfaces. The focal length is 36 to 77 mm at f/4.4 to 6.8. The table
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
| 1 | 36 | 4.4 | 10.15 | 14.23237 |
| 2 | 55 | 6.3 | 3.59 | 36.47591 |
| 3 | 77 | 6.8 | 0.05 | 62.13798 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -38.87 | 1.38 | 1.5949 / 30.7 | element 1, asphere |
| 2 | -45.07 | 0.04 | air | asphere |
| 3 | infinity | 4.75 | air | stop |
| 4 | -33.96 | 1.38 | 1.5949 / 30.7 | element 2, asphere |
| 5 | 30.12 | 0.05 | air |  |
| 6 | 28.6 | 3.04 | 1.4938 / 56.9 | element 3 |
| 7 | -19.72 | 0.1 | air |  |
| 8 | -304.49 | 3.04 | 1.4938 / 56.9 | element 4 |
| 9 | -13.93 | d9 | air |  |
| 10 | -35 | 3.38 | 1.5949 / 30.7 | element 5 |
| 11 | -13.87 | 2.93 | air | asphere |
| 12 | -9.75 | 1.84 | 1.5387 / 40.2 | element 6, asphere |
| 13 | 53.01 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.582E-05 | 1.977E-06 | 1.37E-08 | 2.035E-10 | -8.096E-12 | -5.891E-14 |
| 2 | 0 | 1.198E-04 | 2.615E-06 | 1.521E-08 | 8.628E-10 | -7.193E-12 | -2.013E-13 |
| 4 | 0 | -1.238E-05 | -1.538E-07 | 2.674E-09 | 7.382E-11 | -2.453E-13 | -4.134E-14 |
| 11 | -1 | 6.532E-06 | -1.397E-07 | -1.19E-09 | -7.419E-12 | -1.132E-14 | 1.729E-15 |
| 12 | -1 | 2.417E-05 | -5.041E-08 | -6.779E-09 | 3.424E-13 | 2.95E-13 | 6.475E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 77 | mm | 0.308 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 14 | mm | 0.35 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 36 | mm | 0.52 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 62 | mm | 0.35 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The Abbe number of surface 10 is printed as 36.7 with the index 1.5949. Used here: 30.7, as at all
  other places with this index.
- The first element is nearly without power and corrects the picture. All elements are plastic.
- The table was read by an AI from the text of the patent and traced before it was taken.
