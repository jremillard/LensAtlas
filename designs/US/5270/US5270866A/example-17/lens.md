# Zoom lens, 8 elements, 36 to 68 mm, f/3.6 to 6.3

- lens: US5270866A/example-17
- source: US5270866A
- example: Example 17 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 3.6 to 6.3
- half_field_deg: 31 to 17.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 8 elements and 2
aspheric surfaces. The focal length is 36 to 68 mm at f/3.6 to 6.3, with a half field of 31 to 17.65
degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 31 | 5.89 | 8.99 | 12.3626 |
| 2 | 68 | 6.3 | 17.65 | 0.99 | 2.29 | 39.96544 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -65.83 | 1.21 | 1.72 / 50.2 | element 1 |
| 2 | 23.22 | 0.14 | air |  |
| 3 | 16.92 | 2.55 | 1.68893 / 31.1 | element 2, asphere |
| 4 | 35.47 | d4 | air |  |
| 5 | 23.8 | 3.03 | 1.57135 / 53 | element 3 |
| 6 | -48.05 | 0.19 | air |  |
| 7 | 12.58 | 2.37 | 1.57135 / 53 | element 4 |
| 8 | 42.04 | 0.7 | air |  |
| 9 | -43.93 | 2.76 | 1.84666 / 23.9 | element 5 |
| 10 | 14.15 | 0.74 | air |  |
| 11 | 24.43 | 3.2 | 1.68893 / 31.1 | element 6 |
| 12 | -20.77 | 1 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -21.46 | 2.82 | 1.59551 / 39.2 | element 7 |
| 15 | -11.56 | 2.51 | air |  |
| 16 | -1767.75 | 1.27 | 1.58913 / 61 | element 8, asphere |
| 17 | -69.54 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -7.89E-04 | -8.18E-06 | -1.93E-05 | 4.72E-07 | -1.07E-07 | -8.36E-09 | 5.91E-10 | 7.52E-11 | -9.75E-12 |
| 16 | 0 | -5.78E-02 | 3.88E-05 | -1.52E-04 | 1.04E-06 | -4.68E-07 | -3.58E-08 | -6.69E-10 | 7.55E-10 | -1.6E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 17 in text.md |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | Example 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
