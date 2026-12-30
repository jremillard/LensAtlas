# Zoom lens of plastic for a compact camera, 6 elements, 36 to 77 mm, f/4.4 to 6.8

- lens: US5493448A/example-3
- source: US5493448A
- example: Example 3 in text.md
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
| 1 | 36 | 4.4 | 9.65 | 14.33369 |
| 2 | 55 | 6.3 | 3.42 | 36.37965 |
| 3 | 77 | 6.8 | 0.05 | 61.91033 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.22 | 1.38 | 1.5949 / 30.7 | element 1, asphere |
| 2 | -26.38 | 0.04 | air | asphere |
| 3 | infinity | 5.22 | air | stop |
| 4 | -30.32 | 1.38 | 1.5949 / 30.7 | element 2, asphere |
| 5 | 35.63 | 0.14 | air |  |
| 6 | 34.98 | 3.2 | 1.4938 / 56.9 | element 3 |
| 7 | -19.43 | 0.1 | air |  |
| 8 | 424.75 | 3.2 | 1.4938 / 56.9 | element 4 |
| 9 | -15.21 | d9 | air |  |
| 10 | -30.75 | 3.38 | 1.5949 / 30.7 | element 5 |
| 11 | -13.02 | 2.61 | air | asphere |
| 12 | -9.6 | 1.84 | 1.5387 / 40.2 | element 6, asphere |
| 13 | 51.62 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -7.8E-05 | 2.267E-06 | 2.616E-08 | 4.634E-10 | -8.507E-12 | -4.889E-14 |
| 2 | 0 | 2.022E-06 | 2.554E-06 | 2.212E-08 | 7.913E-10 | -4.3E-12 | -1.361E-13 |
| 4 | 0 | -1.698E-05 | -1.968E-07 | -3.402E-10 | 1.31E-10 | -7.463E-14 | -5.706E-14 |
| 11 | -1 | 1.654E-05 | -1.717E-07 | -1.062E-09 | -4.571E-12 | -1.848E-14 | 1.134E-15 |
| 12 | -1 | 3.965E-05 | -1.21E-07 | -6.236E-09 | 3.44E-12 | 2.935E-13 | -3.494E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 77 | mm | 0.308 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 14 | mm | 0.37 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 36 | mm | 0.42 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 61 | mm | 1 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first element is nearly without power and corrects the picture. All elements are plastic.
- The table was read by an AI from the text of the patent and traced before it was taken.
