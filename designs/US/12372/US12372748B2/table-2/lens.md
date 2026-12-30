# Miniature camera lens, 7 elements, 1.965 mm, f/2.2

- lens: US12372748B2/table-2
- source: US12372748B2
- example: Table 2, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.965
- f_number: 2.2
- half_field_deg: 58.5
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Vivo from a patent on wide-angle lenses for telephones. It has 7 elements
and 14 aspheric surfaces. The focal length is 1.965 mm at f/2.2, with a half field of 58.5 degrees.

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
- Half field: 58.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.01 | 0.612 | 1.54 / 55.98 | element 1, asphere |
| 2 | 1.6 | 0.761 | air | asphere |
| 3 | 3.45 | 0.599 | 1.67 / 19.24 | element 2, asphere |
| 4 | 4.56 | 0.453 | air | asphere |
| 5 | 4.4 | 0.321 | 1.54 / 55.98 | element 3, asphere |
| 6 | 6.93 | 0.203 | air | asphere |
| 7 | infinity | -0.067 | air |  |
| 8 | 3.37 | 0.856 | 1.54 / 55.98 | element 4, asphere |
| 9 | -1.41 | 0.041 | air | asphere |
| 10 | 6.64 | 0.289 | 1.67 / 19.24 | element 5, asphere |
| 11 | 2.35 | 0.719 | air | asphere |
| 12 | -3.68 | 0.826 | 1.54 / 55.98 | element 6, asphere |
| 13 | -0.83 | 0.05 | air | asphere |
| 14 | 2.74 | 0.437 | 1.64 / 23.53 | element 7, asphere |
| 15 | 0.81 | 0.674 | air | asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.2 | filter |
| 17 | infinity | 0.3011215 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 17.795 | 1.8339E-03 | 2.2147E-03 | -6.0843E-04 | 8.3238E-05 | -5.777E-06 | 1.6794E-07 | -5.6031E-13 |
| 2 | -1.533 | 2.5098E-02 | -4.684E-03 | 2.206E-02 | -1.1149E-02 | 3.6892E-03 | -5.9192E-04 | 7.4488E-08 |
| 3 | 1.818 | 4.1047E-02 | 1.8275E-02 | -1.1405E-02 | 1.6662E-02 | -1.0978E-02 | 1.8656E-03 | 5.2744E-05 |
| 4 | 7.35 | 1.3537E-01 | -3.094E-02 | 1.4103E-01 | -1.6805E-01 | 7.1396E-02 | -4.0643E-03 | 1.7491E-04 |
| 5 | -24.91 | 2.0545E-04 | -1.2972E-01 | -1.6076E-01 | 3.1034E-01 | -1.9782E-01 | 6.1971E-02 | -7.2758E-05 |
| 6 | -85.682 | -1.9872E-04 | -1.3382E-01 | -3.0066E-01 | 1.0694E+00 | -1.2959E+00 | 7.0572E-01 | 5.9128E-03 |
| 8 | 3.754 | 7.8232E-02 | -1.8809E-01 | 5.2884E-01 | -1.049E+00 | 7.8666E-01 | 8.6371E-02 | -1.7317E-04 |
| 9 | -19.291 | -4.5728E-01 | 8.552E-01 | -1.2596E+00 | 1.049E+00 | -4.3592E-01 | 1.1613E-02 | 1.5072E-02 |
| 10 | -4.772 | -4.6017E-05 | -7.3935E-01 | 2.0227E+00 | -3.2921E+00 | 2.79E+00 | -1.0456E+00 | -3.6702E-04 |
| 11 | -7.597 | -9.7555E-02 | 5.8877E-02 | -3.7789E-02 | 1.1004E-02 | -1.1098E-03 | 4.0874E-05 | -8.5527E-06 |
| 12 | 0.647 | 4.84E-02 | -3.0615E-02 | 6.134E-03 | 1.0727E-03 | -1.032E-04 | -1.2568E-04 | 1.4613E-06 |
| 13 | -4.529 | -9.161E-02 | 7.8088E-02 | -4.2164E-02 | 1.5828E-02 | -3.2432E-03 | 2.61E-04 | -8.958E-08 |
| 14 | -0.269 | -1.3384E-01 | 3.3464E-02 | -5.7284E-03 | 7.0544E-04 | -6.6428E-05 | 4.2712E-06 | -1.3273E-07 |
| 15 | -5.912 | -5.3309E-02 | 1.32E-02 | -2.4535E-03 | 2.696E-04 | -1.4725E-05 | 1.0536E-07 | 1.4849E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.95 | mm | 0.05 | printed | text before table 2 in text.md: 1.9 mm < focal length < 2 mm |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints no material for the filter; index 1.5168 is assumed. It prints no distance from
  the filter to the image either.
- **Lost sign:** K of surface 13 (rear of lens 6) is printed as 4.529; -4.529 is used. With the
  printed sign the surface would end inside its printed half diameter.
- The text prints only a range for the focal length: 1.9 to 2 mm. The value in the header is
  calculated from the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
