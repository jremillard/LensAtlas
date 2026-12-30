# Zoom lens, 9 elements, 7.15 to 20.57 mm, f/2.47 to 3.09

- lens: US6633437B1/example-3
- source: US6633437B1
- example: Example 3 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 7.15 to 20.57
- f_number: 2.47 to 3.09
- half_field_deg: 32.45 to 12.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
it". It has 9 elements and 2 aspheric surfaces. The focal length is 7.15 to 20.57 mm at f/2.47 to
3.09, with a half field of 32.45 to 12.45 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.15 | 2.47 | 32.45 | 0.6 | 21.36 | 5.18 | 1.61 | 1.998263 |
| 2 | 8.3 | not given | not given | 1.69 | 16.98 | 5.59 | 2 | 2.001552 |
| 3 | 12.13 | not given | not given | 5.84 | 8.34 | 6.53 | 3.21 | 2.003196 |
| 4 | 19.36 | not given | not given | 11.9 | 1.34 | 9.26 | 4.43 | 2.002165 |
| 5 | 20.57 | 3.09 | 12.45 | 13.46 | 1.23 | 9.9 | 4.16 | 2.00917 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.442 | 3.7 | 1.51633 / 64.1 | element 1 |
| 2 | -593.987 | d2 | air |  |
| 3 | 46.83 | 1 | 1.834 / 37.2 | element 2 |
| 4 | 11.259 | 3.53 | air |  |
| 5 | -96.58 | 0.9 | 1.744 / 44.8 | element 3 |
| 6 | 12.933 | 1.47 | air |  |
| 7 | 15.396 | 2.8 | 1.84666 / 23.9 | element 4 |
| 8 | 113.199 | d8 | air |  |
| 9 | infinity | 0.9 | air |  |
| 10 | infinity | 1.2 | air | stop |
| 11 | 9.078 | 2.6 | 1.883 / 40.8 | element 5 |
| 12 | 471.004 | 0.2 | air |  |
| 13 | 10.79 | 2.3 | 1.7433 / 49.3 | element 6, asphere |
| 14 | -19.874 | 0.9 | 1.84666 / 23.9 | element 7 |
| 15 | 5.482 | 1.2 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 14.961 | 2.1 | 1.8061 / 40.7 | element 8, asphere |
| 18 | -176.17 | d18 | air |  |
| 19 | infinity | 3.39 | 1.51633 / 64.1 | element 9 |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.17822 | -1.9118E-04 | -6.4554E-06 | 9.5243E-08 | -1.314E-09 |
| 17 | 0.3911 | -4.4984E-05 | -3.4329E-07 | 2.5514E-08 | -4.5423E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.15 | mm | 0.0286 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 8.3 | mm | 0.0332 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 12.13 | mm | 0.0485 | printed | Example 3 in text.md |
| f_4 | focal length | position 4 | 19.36 | mm | 0.0774 | printed | Example 3 in text.md |
| f_5 | focal length | position 5 | 20.57 | mm | 0.0823 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The exponents of K and A10 of surfaces 13 and 17 are printed with a plus sign (K -1.7822e+01 and
  3.9110e+01, A10 -1.3140e+09 and -4.5423e+10) and were read with a minus sign: only then do the
  rays meet over the aperture and field at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
