# Zoom lens, 8 elements, 29 to 78.08 mm, f/3.6 to 8.5

- lens: US5315439A/example-4
- source: US5315439A
- example: Example 4 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 78.08
- f_number: 3.6 to 8.5
- half_field_deg: 36.9 to 15.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements and 3 aspheric surfaces. The focal length is 29 to 78.08 mm at f/3.6 to 8.5, with a half
field of 36.9 to 15.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 29 | 3.6 | 36.9 | 3.36 | 12.25 | 8.3 |
| 2 | 50.02 | 5.9 | 23 | 6.9 | 6 | 28.17 |
| 3 | 78.08 | 8.5 | 15.3 | 9.69 | 2.75 | 53.94 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -48.126 | 1.5 | 1.834 / 37.2 | element 1 |
| 2 | 827.145 | 2.02 | air |  |
| 3 | 86.943 | 4 | 1.6968 / 55.5 | element 2 |
| 4 | -35.944 | d4 | air |  |
| 5 | -21.729 | 1.5 | 1.73077 / 40.5 | element 3, asphere |
| 6 | 21.987 | 2.43 | 1.80518 / 25.4 | element 4 |
| 7 | 109.603 | 3.85 | air |  |
| 8 | 16.557 | 2.3 | 1.80518 / 25.4 | element 5 |
| 9 | 11.098 | 6.38 | 1.58913 / 61.2 | element 6 |
| 10 | -16.145 | d10 | air | asphere |
| 11 | -44.354 | 3.42 | 1.68893 / 31.1 | element 7, asphere |
| 12 | -19.176 | 2.5 | air |  |
| 13 | -11.58 | 1.4 | 1.7725 / 49.6 | element 8 |
| 14 | 228.86 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -4.0328626E-05 | -3.0242012E-07 | 1.4154205E-09 |
| 10 | 0 | 7.6751422E-05 | 9.2777629E-08 | 1.4241736E-09 |
| 11 | 0 | 4.4758114E-05 | 2.2807597E-07 | 6.4325486E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Example 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.3 | mm | 0.174 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 50.02 | mm | 0.2 | printed | Example 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 28.17 | mm | 0.30012 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 78.08 | mm | 0.312 | printed | Example 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 53.94 | mm | 0.46848 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The powers of ten of most aspheric coefficients are missing in the text of the patent. Used here:
  those of US5363243A, example 1, which prints the same lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
