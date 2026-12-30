# Camera lens, 4 elements, 4.62 mm, f/4

- lens: US7012765B2/example-5
- source: US7012765B2
- example: Example 5, table 5 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.62
- f_number: 4
- half_field_deg: 31.65
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens and image pickup
device". It has 4 elements and 6 aspheric surfaces. The focal length is 4.62 mm at f/4, with a half
field of 31.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.15 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.561 | 1.4 | 1.525 / 56.5 | element 1, asphere |
| 2 | -1.704 | 0.61 | air | asphere |
| 3 | -1.067 | 0.7 | 1.583 / 30 | element 2, asphere |
| 4 | -9.575 | 1.42 | 1.525 / 56.5 | element 3 |
| 5 | -1.324 | 0.15 | air | asphere |
| 6 | 3.004 | 0.75 | 1.583 / 30 | element 4, asphere |
| 7 | 1.608 | 1.24 | air | asphere |
| 8 | infinity | 0.3 | 1.51633 / 64.1 | plate |
| 9 | infinity | 0.2 | air |  |
| 10 | infinity | 0.3 | 1.51633 / 64.1 | plate |
| 11 | infinity | 0.708558 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 30.941 | -4.2034E-02 | -1.13374E-02 | -1.90511E-02 | 0 | 0 |
| 2 | 0.135971 | -4.78147E-03 | -7.47998E-04 | -9.83205E-04 | 0 | 0 |
| 3 | -0.659894 | 4.38158E-02 | 8.09796E-03 | 5.33414E-03 | 0 | 0 |
| 5 | -3.23815 | -5.04236E-02 | 1.94768E-02 | -4.78251E-03 | 8.22955E-04 | -6.25846E-05 |
| 6 | -4.62711 | -1.56563E-02 | 3.13815E-03 | -9.28166E-04 | 1.28099E-04 | -1.02368E-05 |
| 7 | -6.32956 | -1.09488E-02 | 8.20999E-04 | -1.02748E-04 | -4.96748E-06 | 5.93535E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.62 | mm | 0.0185 | printed | Example 5, table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
