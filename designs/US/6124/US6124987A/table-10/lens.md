# Zoom lens, 5 elements, 6.45766 to 12.8878 mm, f/3.1 to 3.8

- lens: US6124987A/table-10
- source: US6124987A
- example: Example 4, table 10
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 6.45766 to 12.8878
- f_number: 3.1 to 3.8
- half_field_deg: 31.8 to 17.8
- wavelength_um: 0.5876
- reading: AI

## Description

A short zoom lens for a small image sensor, by Fuji, with 3 aspheric surfaces. A negative group in
front and a positive group behind move for zooming; the last lens alone moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | focal length | F-number | half field (deg) | d4 | d9 | d11 | bf |
|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 6.45766 | 3.1 | 31.8 | 21.15047 | 3.97118 | 1 | 0.930044 |
| 2 | infinity | not given | not given | not given | 10.68957 | 3.97118 | 2.50912 | 0.928395 |
| 3 | infinity | 12.8878 | 3.8 | 17.8 | 3.59877 | 3.97118 | 4.55065 | 0.924821 |
| 4 | 500 | not given | not given | not given | 21.15047 | 3.82156 | 1.14887 | 0.930318 |
| 5 | 500 | not given | not given | not given | 10.68957 | 3.7243 | 2.75499 | 0.928958 |
| 6 | 500 | not given | not given | not given | 3.59877 | 3.56552 | 4.95532 | 0.925761 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.72368 | 1 | 1.8042 / 46.5 | element 1, asphere |
| 2 | 9.19127 | 2.973668 | air |  |
| 3 | 12.47048 | 2.155528 | 1.84666 / 23.8 | element 2 |
| 4 | 19.0504 | d4 | air |  |
| 5 | infinity | 0.2 | air | stop |
| 6 | 4.57962 | 4.758498 | 1.67969 / 54.17 | element 3, asphere |
| 7 | -15.84793 | 0.447248 | air | asphere |
| 8 | -14.67994 | 1 | 1.84666 / 23.8 | element 4 |
| 9 | 5.70119 | d9 | air |  |
| 10 | 9.01692 | 2.116799 | 1.694861 / 39.64 | element 5 |
| 11 | 55.70163 | d11 | air |  |
| 12 | infinity | 2.3 | 1.516 / 64.1 | glass plate |
| 13 | infinity | bf | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.023356 | 4.6127E-05 | 1.32652E-07 | -5.25054E-10 | 4.27477E-12 |
| 6 | 0.297869 | -6.09241E-04 | 3.11555E-05 | -9.08983E-06 | 5.29995E-07 |
| 7 | -0.493209 | 3.05335E-03 | 4.84476E-04 | -9.19806E-05 | 1.38207E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45766 | mm | 0.025830622 | printed | text of example 4 |
| f_3 | focal length | position 3 | 12.8878 | mm | 0.0515512158 | printed | text of example 4 |
| f_g1 | focal length, front group, surfaces 1 to 4 |  | -20.283 | mm | 0.1622641534 | printed | text of example 4 |
| f_g2 | focal length, rear group, surfaces 5 to 11, position 1 | position 1 | 11.2 | mm | 0.0896002753 | printed | text of example 4 |
| f_e5 | focal length, element 5, surfaces 10 to 11 |  | 15.1091 | mm | 0.1208724154 | printed | text of example 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The formula of the aspheres is printed with 1 - K. In table 1 the numbers only bring the rays
  together as 1 + K, the usual form: K is taken as printed.
- Positions 1 to 3 are for an object at infinity, positions 4 to 6 for an object 500 mm from the
  lens (table 12). The patent prints no focal length for the middle position.
- The focal length of the last lens comes out 0.6 % longer than printed; the other focal lengths
  agree better.
- The table was read by an AI from the text of the patent and traced before it was taken.
