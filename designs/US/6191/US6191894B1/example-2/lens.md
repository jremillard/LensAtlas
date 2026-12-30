# Zoom lens, 11 elements, 4.5 to 45 mm, f/1.83 to 2.69

- lens: US6191894B1/example-2
- source: US6191894B1
- example: Tables 4 to 6 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 45
- f_number: 1.83 to 2.69
- half_field_deg: 27 to 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sharp Kabushiki Kaisha from the patent "Zoom lens and imaging device incorporating
the same". It has 11 elements and 4 aspheric surfaces. The focal length is 4.5 to 45 mm at f/1.83 to
2.69, with a half field of 27 to 2.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d16 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.5 | 1.83 | 27 | 0.39 | 9.3 | 1.53 | 0.6 | 1.117511 |
| 2 | 26 | 2.3 | 5 | 7.63 | 2.1 | 0.46 | 1.67 | 1.038415 |
| 3 | 45 | 2.69 | 2.9 | 9.3 | 0.4 | 1.42 | 0.71 | 1.049692 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.072 | 0.5 | 1.92286 / 20.9 | element 1 |
| 2 | 13.468 | 4.34 | 1.6779 / 50.6 | element 2 |
| 3 | -77.514 | 0.1 | air |  |
| 4 | 11.061 | 2.2 | 1.56384 / 60.8 | element 3 |
| 5 | 20.097 | d5 | air |  |
| 6 | 24.184 | 0.5 | 1.8061 / 33.3 | element 4 |
| 7 | 4.829 | 1.2 | air |  |
| 8 | -6.403 | 0.5 | 1.883 / 40.8 | element 5 |
| 9 | 3.781 | 1.27 | 1.92286 / 20.9 | element 6 |
| 10 | 29.963 | d10 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 6.008 | 2.02 | 1.58913 / 61.3 | element 7, asphere |
| 13 | -32.795 | d13 | air | asphere |
| 14 | 4.058 | 0.5 | 1.84666 / 23.8 | element 8 |
| 15 | 2.637 | 2.2 | 1.58313 / 59.5 | element 9 |
| 16 | -12.367 | d16 | air | asphere |
| 17 | 39.15 | 0.5 | 1.883 / 40.8 | element 10 |
| 18 | 2.791 | 1.47 | air |  |
| 19 | infinity | 1.6 | 1.5168 / 64.2 | infrared cut filter |
| 20 | infinity | 0.94 | air |  |
| 21 | 8.664 | 1.74 | 1.60578 / 44 | element 11 |
| 22 | -8.313 | 0.1 | air | asphere |
| 23 | infinity | 2.25 | 1.5168 / 64.2 | low-pass filter and cover glass |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -7.49387E-04 | 1.12513E-04 | -1.32095E-05 | 4.67631E-07 |
| 13 | 0 | 3.12888E-04 | 9.40397E-05 | -1.34729E-05 | 5.48287E-07 |
| 16 | 0 | 3.61762E-03 | -3.72745E-04 | 6.41189E-05 | -5.78093E-06 |
| 22 | 0 | -1.9749E-03 | 3.30992E-04 | -5.38584E-05 | 3.11231E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.018 | printed | Tables 4 to 6 in text.md |
| f_2 | focal length | position 2 | 26 | mm | 0.104 | printed | Tables 4 to 6 in text.md |
| f_3 | focal length | position 3 | 45 | mm | 0.18 | printed | Tables 4 to 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Five exponents of the aspheric terms are printed as E-01 (terms c of surfaces 13 and 22, d of
  surfaces 12, 13 and 22). They are taken as E-05, E-05, E-07, E-07 and E-06: for surfaces 12 and 13
  only these powers bring the rays from the axis together in all three positions, for surface 22
  they are those of example 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
