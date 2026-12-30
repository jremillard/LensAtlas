# Zoom lens, 6 elements, 6.70613 to 18.6782 mm, f/2.9 to 4.7

- lens: US6124987A/table-18
- source: US6124987A
- example: Example 6, table 18
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 6.70613 to 18.6782
- f_number: 2.9 to 4.7
- half_field_deg: 30.8 to 12.1
- wavelength_um: 0.5876
- reading: AI

## Description

A short zoom lens for a small image sensor, by Fuji, with 9 aspheric surfaces. A negative group in
front and a positive group behind move for zooming; the last lens alone moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | focal length | F-number | half field (deg) | d4 | d11 | d13 | bf |
|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 6.70613 | 2.9 | 30.8 | 17.17793 | 3.94863 | 1.50038 | 1.012431 |
| 2 | infinity | not given | not given | not given | 6.31519 | 3.94863 | 5.94543 | 1.005285 |
| 3 | infinity | 18.6782 | 4.7 | 12.1 | 1.49475 | 3.94863 | 11.43942 | 0.988298 |
| 4 | 500 | not given | not given | not given | 17.17793 | 3.79391 | 1.65449 | 1.012897 |
| 5 | 500 | not given | not given | not given | 6.31519 | 3.6052 | 6.28835 | 1.006553 |
| 6 | 500 | not given | not given | not given | 1.49475 | 3.23652 | 12.15153 | 0.988481 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.03035 | 0.8 | 1.8042 / 46.5 | element 1, asphere |
| 2 | 6.17918 | 2.328578 | air |  |
| 3 | 13.34897 | 2.034413 | 1.84666 / 23.8 | element 2, asphere |
| 4 | 26.66507 | d4 | air | asphere |
| 5 | 6.39363 | 2.051355 | 1.595841 / 61.06 | element 3, asphere |
| 6 | 1731.37898 | 0.200042 | air | asphere |
| 7 | infinity | 2.298918 | air | stop |
| 8 | 6.80296 | 1.61721 | 1.716975 / 51.32 | element 4, asphere |
| 9 | 40.82105 | 0.327082 | air | asphere |
| 10 | -37.77417 | 0.8 | 1.84666 / 23.8 | element 5 |
| 11 | 5.4707 | d11 | air |  |
| 12 | 12.71762 | 3.016403 | 1.673289 / 31.9 | element 6, asphere |
| 13 | -207.35833 | d13 | air | asphere |
| 14 | infinity | 2.9 | 1.5168 / 64.17 | glass plate |
| 15 | infinity | bf | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.017592 | 4.12829E-04 | -1.39883E-05 | 2.65921E-07 | -1.81305E-09 |
| 3 | -0.472999 | -8.28729E-04 | 6.27939E-06 | 1.2425E-07 | -1.50934E-08 |
| 4 | -0.046049 | -8.57675E-04 | 5.18895E-06 | -2.58998E-07 | -2.7612E-09 |
| 5 | -0.074618 | -6.06079E-05 | 6.31403E-07 | 7.76812E-07 | -7.57451E-08 |
| 6 | -6.1e-08 | -1.56773E-04 | 7.18881E-07 | 1.93463E-06 | -1.83474E-07 |
| 8 | 0.095177 | -9.56957E-04 | -4.33607E-05 | -3.43505E-06 | -6.36908E-07 |
| 9 | -0.002725 | -1.76801E-04 | -2.08501E-06 | -1.82401E-05 | 5.35074E-07 |
| 12 | -0.031177 | 1.60253E-04 | 2.441E-05 | -3.4563E-06 | 1.69326E-07 |
| 13 | -2e-06 | 2.63175E-04 | 1.7026E-05 | -2.39111E-06 | 1.17168E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.70613 | mm | 0.0268245191 | printed | text of example 6 |
| f_3 | focal length | position 3 | 18.6782 | mm | 0.0747129517 | printed | text of example 6 |
| f_g1 | focal length, front group, surfaces 1 to 4 |  | -14.0588 | mm | 0.1124705157 | printed | text of example 6 |
| f_g2 | focal length, rear group, surfaces 5 to 13, position 1 | position 1 | 11.6714 | mm | 0.0933711355 | printed | text of example 6 |
| f_e6 | focal length, element 6, surfaces 12 to 13 |  | 17.7647 | mm | 0.1421176955 | printed | text of example 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The formula of the aspheres is printed with 1 - K. In table 1 the numbers only bring the rays
  together as 1 + K, the usual form: K is taken as printed.
- Positions 1 to 3 are for an object at infinity, positions 4 to 6 for an object 500 mm from the
  lens (table 22). The patent prints no focal length for the middle position.
- The focal length of the last lens comes out 0.7 % longer than printed; the other focal lengths
  agree better.
- The table was read by an AI from the text of the patent and traced before it was taken.
