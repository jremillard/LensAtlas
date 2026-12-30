# Zoom lens, 13 elements, 5.983 to 70.898 mm, f/2.861 to 2.863

- lens: US7139130B2/example-1
- source: US7139130B2
- example: Numerical example 1, tables 4 to 6 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.983 to 70.898
- f_number: 2.861 to 2.863
- half_field_deg: 32.018 to 2.866
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens, and optical
apparatus using the same". It has 13 elements and 4 aspheric surfaces. The focal length is 5.983 to
70.898 mm at f/2.861 to 2.863, with a half field of 32.018 to 2.866 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.983 | 2.861 | 32.018 | 0.7 | 35.55 | 10.433 | 2 | 3.554677 |
| 2 | 32.752 | 2.869 | 6.204 | 27.515 | 8.735 | 5.047 | 7.387 | 3.552597 |
| 3 | 70.898 | 2.863 | 2.866 | 34.15 | 2.1 | 8.887 | 3.546 | 3.553703 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.631 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 41.383 | 7.8 | 1.497 / 81.6 | element 2 |
| 3 | -186.83 | 0.15 | air |  |
| 4 | 34.011 | 4.7 | 1.7725 / 49.6 | element 3 |
| 5 | 78.408 | d5 | air |  |
| 6 | 78.408 | 0.7 | 1.835 / 42.7 | element 4 |
| 7 | 7.855 | 4.8 | air |  |
| 8 | -29 | 0.7 | 1.6968 / 55.5 | element 5 |
| 9 | -500 | 0.26 | air |  |
| 10 | 33.554 | 2.8 | 1.84666 / 23.8 | element 6 |
| 11 | -27.693 | 1.25 | 1.60602 / 57.5 | element 7 |
| 12 | 43 | d12 | air | asphere |
| 13 | infinity | 1.7 | air | stop |
| 14 | 17.33 | 2.45 | 1.66547 / 55.2 | element 8, asphere |
| 15 | -28.904 | 4.56 | air | asphere |
| 16 | 15.12 | 1.8 | 1.60311 / 60.7 | element 9 |
| 17 | -700 | 0.7 | 1.84666 / 23.8 | element 10 |
| 18 | 10.423 | d18 | air |  |
| 19 | 14.936 | 2.45 | 1.6968 / 55.5 | element 11 |
| 20 | -33.339 | 1.2 | 1.835 / 42.7 | element 12 |
| 21 | 500 | 2 | 1.5145 / 63.1 | element 13 |
| 22 | -50 | d22 | air | asphere |
| 23 | infinity | 2.7 | 1.51633 / 64 | plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 12 | 0 | -8.67123E-05 | 5.17987E-08 | -3.70414E-08 | 1.19723E-09 | -2.55646E-11 | 2.53818E-13 | -1.05602E-15 |
| 14 | -0.00946916 | -1.34448E-04 | -5.79975E-06 | 1.8509E-07 | -1.11735E-08 | 9.31161E-11 | 2.89462E-12 | -1.22091E-13 |
| 15 | -40.3704 | -2.94271E-04 | -8.30678E-07 | 1.51931E-08 | -4.65896E-09 | 0 | 0 | 0 |
| 22 | 0 | 8.92187E-05 | -1.45953E-06 | 2.94214E-08 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.983 | mm | 0.0239 | printed | Numerical example 1, tables 4 to 6 in text.md |
| f_2 | focal length | position 2 | 32.752 | mm | 0.131 | printed | Numerical example 1, tables 4 to 6 in text.md |
| f_3 | focal length | position 3 | 70.898 | mm | 0.284 | printed | Numerical example 1, tables 4 to 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
