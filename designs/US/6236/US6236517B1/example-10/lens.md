# Zoom lens, 9 elements, 39.67 to 101.24 mm, f/4 to 7.8

- lens: US6236517B1/example-10
- source: US6236517B1
- example: Example 10 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.67 to 101.24
- f_number: 4 to 7.8
- half_field_deg: 28.6 to 12.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 1 aspheric
surface. The focal length is 39.67 to 101.24 mm at f/4 to 7.8, with a half field of 28.6 to 12.05
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- K is printed as the usual conic constant.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d16 |
|---|---|---|---|---|---|---|
| 1 | 39.67 | 4 | 28.6 | 0.9 | 15.7 | 3.713107 |
| 2 | 64.41 | not given | not given | 12.13 | 7.21 | 21.93013 |
| 3 | 101.24 | 7.8 | 12.05 | 21.64 | 1.19 | 46.26756 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.86 | 1.2 | 1.84665 / 23.9 | element 1 |
| 2 | 35.26 | 0.3 | air |  |
| 3 | 24.35 | 2.8 | 1.48749 / 70.2 | element 2 |
| 4 | 166.6 | d4 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | -17.23 | 1.2 | 1.48749 / 70.2 | element 3 |
| 7 | -168.98 | 8.49 | 1.80517 / 25.4 | element 4 |
| 8 | -33.56 | 4.74 | air |  |
| 9 | 36 | 1.1 | 1.84665 / 23.9 | element 5 |
| 10 | 17.05 | 5.3 | 1.58312 / 59.4 | element 6 |
| 11 | -30.35 | d11 | air | asphere |
| 12 | -49.04 | 3.4 | 1.69894 / 30.1 | element 7 |
| 13 | -25.21 | 1.1 | 1.58913 / 61.2 | element 8 |
| 14 | 85.79 | 8 | air |  |
| 15 | -65.34 | 1.5 | 1.63853 / 55.4 | element 9 |
| 16 | 169.94 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.03015 | 8.045E-06 | -1.134E-07 | 1.843E-09 | -1.305E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.67 | mm | 0.159 | printed | Example 10 in text.md |
| f_2 | focal length | position 2 | 64.41 | mm | 0.258 | printed | Example 10 in text.md |
| f_3 | focal length | position 3 | 101.24 | mm | 0.405 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 2 is printed as 35.56 and taken as 35.26. All three
  focal lengths then follow within 0.1 %; as printed they are 1 to 2 % off. The radius 156.60 for
  surface 4 instead of 166.60 would do nearly the same.
- US6028716A prints the same example with the same number.
- The table was read by an AI from the text of the patent and traced before it was taken.
