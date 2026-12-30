# Camera lens, 10 elements, 1 mm, f/2.8

- lens: US3864026A/example-2
- source: US3864026A
- example: Example 2 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 49
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "Wide angle photographic lens". It has 10
elements and one aspheric surface. The focal length is 1 mm at f/2.8, with a half field of 49
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.07655 behind surface 13, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.7549 | 0.1224 | 1.691 / 54.71 | element 1 |
| 2 | 1.171 | 0.5516 | air |  |
| 3 | 3.532 | 0.2765 | 1.8052 / 25.43 | element 2 |
| 4 | -317.02 | 0.003 | air |  |
| 5 | 2.462 | 0.0744 | 1.713 / 53.85 | element 3 |
| 6 | 0.8898 | 0.4677 | air |  |
| 7 | -5.0772 | 0.8062 | 1.713 / 53.85 | element 4 |
| 8 | -0.8937 | 0.0656 | 1.5731 / 42.58 | element 5 |
| 9 | -2.9405 | 0.1064 | air |  |
| 10 | 1.0377 | 0.0546 | 1.691 / 54.71 | element 6 |
| 11 | 0.6213 | 0.2085 | air |  |
| 12 | 0.9028 | 0.6039 | 1.5481 / 45.75 | element 7 |
| 13 | -1.0353 | 0.1531 | air |  |
| 14 | -1.0857 | 0.4305 | 1.7847 / 26.08 | element 8 |
| 15 | 3.6924 | 0.0591 | air | asphere |
| 16 | -2.2744 | 0.1046 | 1.5038 / 66.99 | element 9 |
| 17 | -0.8466 | 0.0027 | air |  |
| 18 | -2.6585 | 0.1112 | 1.6127 / 58.58 | element 10 |
| 19 | -1.0537 | 1.862 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -1 | 1.637834E-01 | 1.279149E-03 | 1.687399E-04 | 2.49306E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 2 in text.md |
| bf | paraxial focus from the last surface |  | 1.862 | mm | 0.009 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Asphere: surface 15; the text gives the coefficients behind the lens tables. The sagitta is c_1 H²
  + c_2 H⁴ + c_3 H⁶ and so on, where c_1 is the reciprocal of twice the vertex radius. That is a
  parabola with added terms, so K is -1 and A4, A6 and so on are the printed c_2, c_3 and so on.
- Stop: the patent names this space as the place of the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
