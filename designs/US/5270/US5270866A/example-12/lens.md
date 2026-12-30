# Zoom lens, 9 elements, 36 to 67.9 mm, f/3.6 to 6.3

- lens: US5270866A/example-12
- source: US5270866A
- example: Example 12 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 67.9
- f_number: 3.6 to 6.3
- half_field_deg: 31 to 17.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 9 elements and 1
aspheric surface. The focal length is 36 to 67.9 mm at f/3.6 to 6.3, with a half field of 31 to
17.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent also gives a term in r² (A2) for some surfaces, which changes the focal length: it
  counts in all focal lengths.
- The patent marks the even terms with A, B, C and the odd ones (r³, r⁵, r⁷ and r⁹) with A', B', C',
  D' (examples 7 to 14), or with a and b (examples 15 to 17). The formula itself is only a picture
  in the text; this order gives the printed focal lengths.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 31 | 7.4 | 8.44 | 10.43117 |
| 2 | 49.5 | not given | not given | 3 | 6.27 | 19.3239 |
| 3 | 67.9 | 6.3 | 17.65 | 2.43 | 1.87 | 37.32788 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -48.92 | 1.2 | 1.72 / 50.2 | element 1 |
| 2 | 33.35 | 0.13 | air |  |
| 3 | 17.6 | 2.95 | 1.68893 / 31.1 | element 2, asphere |
| 4 | 27.81 | d4 | air |  |
| 5 | 21.83 | 3.42 | 1.57135 / 53 | element 3 |
| 6 | -40.38 | 0.18 | air |  |
| 7 | 12.73 | 2.92 | 1.57135 / 53 | element 4 |
| 8 | 33.66 | 0.77 | air |  |
| 9 | -42.35 | 1.98 | 1.84666 / 23.9 | element 5 |
| 10 | 13.66 | 0.73 | air |  |
| 11 | 21.97 | 2.29 | 1.68893 / 31.1 | element 6 |
| 12 | -23.54 | 1.2 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -33.98 | 3.16 | 1.68893 / 31.1 | element 7 |
| 15 | -12.34 | 1.26 | air |  |
| 16 | -11.68 | 1 | 1.7725 / 49.6 | element 8 |
| 17 | -39.09 | 2.4 | air |  |
| 18 | -13.02 | 1.27 | 1.7725 / 49.6 | element 9 |
| 19 | -22.84 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 4.062E-05 | -1.011E-05 | -1.887E-05 | 3.103E-07 | -1.151E-07 | -3.411E-09 | 4.735E-10 | 2.694E-11 | -5.007E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.6111 | printed | Example 12 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.6111 | printed | Example 12 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.6111 | printed | Example 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives 35.87, 49.27 and 67.42 for the focal lengths (printed: 36, 49.5 and 67.9), 0.4 to
  0.7 % less. The printed ratios f1/fT, f3/fT and length/fT agree with the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
