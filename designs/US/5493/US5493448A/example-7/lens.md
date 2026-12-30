# Zoom lens of plastic for a compact camera, 6 elements, 36.01 to 77.07 mm, f/4.4 to 6.8

- lens: US5493448A/example-7
- source: US5493448A
- example: Example 7 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.01 to 77.07
- f_number: 4.4 to 6.8
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom lens having weak front lens group". It
has 6 elements and 5 aspheric surfaces. The focal length is 36.01 to 77.07 mm at f/4.4 to 6.8. The
table gives 3 positions.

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
| 1 | 36.01 | 4.4 | 9.64 | 14.27648 |
| 2 | 55.03 | 6.3 | 3.42 | 36.21379 |
| 3 | 77.07 | 6.8 | 0.05 | 61.58989 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.12 | 1.38 | 1.5949 / 30.7 | element 1, asphere |
| 2 | -20.7 | 2 | air | asphere |
| 3 | infinity | 3.57 | air | stop |
| 4 | -26.01 | 1.38 | 1.5949 / 30.7 | element 2, asphere |
| 5 | 43.83 | 0.14 | air |  |
| 6 | 40.45 | 3.2 | 1.4938 / 56.9 | element 3 |
| 7 | -19.5 | 0.1 | air |  |
| 8 | 196.79 | 3.2 | 1.4938 / 56.9 | element 4 |
| 9 | -15.32 | d9 | air |  |
| 10 | -29.12 | 3.38 | 1.5949 / 30.7 | element 5 |
| 11 | -13.11 | 2.8 | air | asphere |
| 12 | -9.78 | 1.84 | 1.5387 / 40.2 | element 6, asphere |
| 13 | 53.5 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.014E-04 | 1.832E-06 | 1.962E-08 | 3.655E-10 | -1.033E-11 | -6.551E-14 |
| 2 | 0 | -3.027E-05 | 1.928E-06 | 1.354E-08 | 6.466E-10 | -6.909E-12 | -2.016E-13 |
| 4 | 0 | -3.02E-05 | -4.093E-07 | -1.505E-09 | 9.523E-11 | -1.208E-12 | -8.118E-14 |
| 11 | -1 | 1.672E-05 | -1.786E-07 | -1.277E-09 | -5.269E-12 | -1.302E-14 | 1.216E-15 |
| 12 | -1 | 4.083E-05 | -1.527E-07 | -6.321E-09 | 3.343E-12 | 3E-13 | -4.536E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.01 | mm | 0.144 | printed | Example 7 in text.md |
| f_2 | focal length | position 2 | 55.03 | mm | 0.22 | printed | Example 7 in text.md |
| f_3 | focal length | position 3 | 77.07 | mm | 0.41 | printed | Example 7 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 14.34 | mm | 0.1 | printed | Example 7 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 36.36 | mm | 0.16 | printed | Example 7 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 62.03 | mm | 0.48 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first element is nearly without power and corrects the picture. All elements are plastic.
- The table was read by an AI from the text of the patent and traced before it was taken.
