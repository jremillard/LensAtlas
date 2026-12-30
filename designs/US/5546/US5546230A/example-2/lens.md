# Zoom lens, 9 elements, 1 to 7.27 mm, f/2.05 to 2.8

- lens: US5546230A/example-2
- source: US5546230A
- example: Example 2 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.27
- f_number: 2.05 to 2.8
- half_field_deg: 27.88 to 4.16
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 5 aspheric
surfaces. The focal length is 1 to 7.27 mm at f/2.05 to 2.8, with a half field of 27.88 to 4.16
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d12 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.05 | 27.88 | 0.12 | 2.21 | 0.85 | 0.43 | 0.2012429 |
| 2 | 2.89 | not given | not given | 1.35 | 0.98 | 0.42 | 0.86 | 0.2026866 |
| 3 | 7.27 | 2.8 | 4.16 | 2.08 | 0.26 | 0.74 | 0.55 | 0.1803507 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.513 | 0.118 | 1.84666 / 23.8 | element 1 |
| 2 | 1.788 | 0.086 | air |  |
| 3 | 1.857 | 1.036 | 1.60311 / 60.7 | element 2, asphere |
| 4 | -8.055 | d4 | air | asphere |
| 5 | -24.157 | 0.107 | 1.883 / 40.8 | element 3 |
| 6 | 0.866 | 0.373 | air |  |
| 7 | -1.592 | 0.107 | 1.51742 / 52.4 | element 4 |
| 8 | 1.145 | 0.291 | 1.84666 / 23.8 | element 5 |
| 9 | 9.961 | d9 | air |  |
| 10 | infinity | 0.19 | air | stop |
| 11 | 1.378 | 0.496 | 1.58913 / 61.2 | element 6, asphere |
| 12 | -44.217 | d12 | air |  |
| 13 | 1.815 | 0.107 | 1.84666 / 23.8 | element 7 |
| 14 | 0.898 | 0.011 | air |  |
| 15 | 0.934 | 0.561 | 1.58913 / 61.2 | element 8 |
| 16 | -3.224 | d16 | air | asphere |
| 17 | -2.063 | 0.107 | 1.8061 / 33.3 | element 9 |
| 18 | -4.905 | 0.496 | air | asphere |
| 19 | infinity | 0.863 | 1.51633 / 64.2 | plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.07806 | 2.349E-03 | -4.347E-04 | 0 | 0 |
| 4 | 9.802 | 1.05E-02 | -2.064E-03 | 0 | 0 |
| 11 | -0.8659 | -1.354E-02 | 5.787E-03 | -5.427E-03 | 2.752E-03 |
| 16 | -1.202 | 2.997E-02 | 5.85E-02 | -1.051E-01 | -3.643E-01 |
| 18 | 18.18 | -1.978E-02 | 3.777E-01 | -1.178E+00 | 1.173E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 2.89 | mm | 0.0116 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 7.27 | mm | 0.0291 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 14 is printed as 1.898. Used here: 0.898. Then all three focal lengths fit
  within 0.1 % and the image stays in place.
- Lengths are for a wide-angle focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
