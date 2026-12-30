# Zoom lens, 8 elements, 1 to 2 mm, f/2.83 to 4

- lens: US6903878B2/example-3
- source: US6903878B2
- example: Example 3 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2
- f_number: 2.83 to 4
- half_field_deg: 33.7 to 18.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
8 elements and 3 aspheric surfaces. The focal length is 1 to 2 mm at f/2.83 to 4, with a half field
of 33.7 to 18.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.83 | 33.7 | 1.12 | 0.63 | 0.98 | 0.41 | 0.1546568 |
| 2 | 1.49 | not given | not given | 0.48 | 0.34 | 1.51 | 0.48 | 0.1582442 |
| 3 | 2 | 4 | 18.45 | 0.32 | 0.02 | 2.09 | 0.57 | 0.1414719 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.626 | 0.21 | 1.6747 / 54.9 | element 1 |
| 2 | 0.889 | 0.19 | air | asphere |
| 3 | 3.001 | 0.1 | 1.72825 / 28.5 | element 2 |
| 4 | 1.283 | 0.16 | air |  |
| 5 | 1.459 | 0.24 | 1.84666 / 23.8 | element 3 |
| 6 | 5.162 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 0.919 | 0.38 | 1.6935 / 53.2 | element 4, asphere |
| 9 | -2.044 | 0.08 | 1.517417 / 52.4 | element 5 |
| 10 | 0.774 | 0.22 | air |  |
| 11 | 3.028 | 0.08 | 1.84666 / 23.8 | element 6 |
| 12 | 0.901 | 0.35 | 1.772499 / 49.6 | element 7 |
| 13 | -4.89 | d13 | air |  |
| 14 | 2.376 | 0.25 | 1.58313 / 59.5 | element 8, asphere |
| 15 | -29.221 | d15 | air |  |
| 16 | infinity | 0.48 | 1.51633 / 64.2 | plate |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.52672E-01 | -2.34195E-02 | -1.74716E-01 | -1.70037E-01 |
| 8 | 0 | -1.06474E-01 | -1.00932E-01 | 0 | 0 |
| 14 | 0 | -7.19291E-02 | 5.65792E-02 | -8.16574E-02 | 2.5109E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.011 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 1.49 | mm | 0.011 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 2 | mm | 0.011 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a shortest focal length of 1.
- Misprint corrected: the term A6 of surface 8 is printed as 0.100932 and taken as -0.100932. With
  the printed sign the light on the axis is spread over 0.08 to 0.2 at f/3, with a minus sign over
  0.01 to 0.02, and no other single change does as well.
- The table was read by an AI from the text of the patent and traced before it was taken.
