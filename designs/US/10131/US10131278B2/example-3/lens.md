# Miniature camera lens, 6 elements, 5.23 mm

- lens: US10131278B2/example-3
- source: US10131278B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.23
- f_number: not given
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ricoh Company, Ltd. from the patent "Imaging lens, camera,
vehicle-mounted camera, sensing device, and vehicle-mounted sensing device". It has 6 elements and 8
aspheric surfaces. The focal length is 5.23 mm, with a half field of 34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 34.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.851 | 1.25 | 1.51633 / 64.14 | element 1 |
| 2 | 2.938 | 0.76 | air |  |
| 3 | 11.393 | 1.54 | 1.6379 / 23.2 | element 2, asphere |
| 4 | 7.838 | 0.22 | air | asphere |
| 5 | infinity | 0.4 | air | stop |
| 6 | infinity | 3.96 | 1.804 / 46.58 | element 3 |
| 7 | -5.708 | 0.1 | air |  |
| 8 | 4.319 | 2.25 | 1.535 / 55.73 | element 4, asphere |
| 9 | -8.156 | 0.1 | air | asphere |
| 10 | -13.129 | 0.75 | 1.6379 / 23.2 | element 5, asphere |
| 11 | 3.963 | 1.52 | air | asphere |
| 12 | 3.579 | 2.15 | 1.535 / 55.73 | element 6, asphere |
| 13 | 5.671 | 0.42 | air | asphere |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.072882 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -66.6899 | 8.06E-04 | -3.689E-04 | -1.54536E-04 | 6.42209E-05 | -7.45152E-06 | 0 |
| 4 | -1.92601 | -3.65331E-03 | 5.38174E-04 | -1.44496E-05 | -1.1533E-05 | 0 | 0 |
| 8 | 0 | -1.3875E-03 | -1.92842E-04 | 5.91015E-06 | -5.4832E-07 | 0 | 0 |
| 9 | 0 | -4.5331E-03 | 1.6749E-03 | -3.77324E-04 | 3.78591E-05 | -1.0161E-06 | -3.3731E-08 |
| 10 | 0 | -1.80315E-04 | 3.50545E-03 | -1.03919E-03 | 1.18993E-04 | -4.72691E-06 | 0 |
| 11 | -0.27824 | -1.41101E-03 | 4.56062E-03 | -9.64981E-04 | 6.63678E-05 | 0 | 0 |
| 12 | -4.87874 | 6.34E-04 | 8.44804E-05 | 2.19771E-05 | -2.26815E-06 | 0 | 0 |
| 13 | 0 | -9.20714E-03 | 2.31367E-04 | 9.39952E-06 | 2.94167E-06 | -7.46495E-07 | 3.06328E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.23 | mm | 0.0209 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
