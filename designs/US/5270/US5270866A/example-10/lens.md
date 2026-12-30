# Zoom lens, 8 elements, 29.2 to 67.1 mm, f/3.4 to 6.8

- lens: US5270866A/example-10
- source: US5270866A
- example: Example 10 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.2 to 67.1
- f_number: 3.4 to 6.8
- half_field_deg: 36.5 to 17.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 8 elements and 2
aspheric surfaces. The focal length is 29.2 to 67.1 mm at f/3.4 to 6.8, with a half field of 36.5 to
17.8 degrees. The table gives 3 positions.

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
| 1 | 29.2 | 3.4 | 36.5 | 13.16 | 10.42 | 8.807933 |
| 2 | 50.5 | not given | not given | 3 | 6.96 | 22.60491 |
| 3 | 67.1 | 6.8 | 17.8 | 2.25 | 2.8 | 39.18407 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -102.9 | 1.82 | 1.72 / 50.2 | element 1 |
| 2 | 21.35 | 0.45 | air |  |
| 3 | 16.73 | 3.51 | 1.68893 / 31.1 | element 2, asphere |
| 4 | 32.21 | d4 | air |  |
| 5 | 27.3 | 3.16 | 1.57135 / 53 | element 3 |
| 6 | -59.14 | 0.43 | air |  |
| 7 | 13.17 | 2.65 | 1.57135 / 53 | element 4 |
| 8 | 91.04 | 0.6 | air |  |
| 9 | -42.82 | 3.39 | 1.84666 / 23.9 | element 5 |
| 10 | 15.57 | 0.45 | air |  |
| 11 | 32.62 | 2.69 | 1.68893 / 31.1 | element 6 |
| 12 | -21.48 | 1.27 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -29.25 | 3.08 | 1.68893 / 31.1 | element 7 |
| 15 | -12.37 | 2.11 | air |  |
| 16 | -43.38 | 1.35 | 1.66672 / 48.3 | element 8, asphere |
| 17 | -83.38 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 3.833E-05 | -1.468E-05 | -8.615E-08 | 4.011E-10 | -2.762E-12 | 0 | 0 | 0 |
| 16 | 0 | -4.502E-02 | -1.211E-04 | -2.423E-07 | -2.279E-09 | -7.527E-11 | 6.036E-15 | 8.063E-15 | -4.076E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.2 | mm | 0.117 | printed | Example 10 in text.md |
| f_2 | focal length | position 2 | 50.5 | mm | 0.202 | printed | Example 10 in text.md |
| f_3 | focal length | position 3 | 67.1 | mm | 0.268 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
