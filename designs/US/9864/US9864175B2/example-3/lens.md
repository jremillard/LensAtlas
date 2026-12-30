# Projection zoom lens, 14 elements, 5.79 mm, f/2.55

- lens: US9864175B2/example-3
- source: US9864175B2
- example: Example 3, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 5.79
- f_number: 2.55
- half_field_deg: 62.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Ricoh from the patent "Lens for projection, and image display device". It
has 14 elements with 5 aspheric surfaces. The focal length is 5.79 mm at f/2.55, with a half field
of 62.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 20. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d14 | d20 | d31 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 5.79 | 2.55 | 62.7 | 7.84 | 3.41 | 0.12294 | 695 |
| 2 | 5.79 | 2.55 | 62.7 | 7.54 | 3.71 | 0.128663 | 517 |
| 3 | 5.79 | 2.55 | 62.7 | 8.43 | 2.81 | 0.1283451 | 1045 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -60.794 | 6.5 | 1.5247 / 56.2 | asphere |
| 2 | 57.885 | 17.8 | air | asphere |
| 3 | 47.74 | 1.5 | 2.0027 / 19.3 |  |
| 4 | 31.084 | 3.2 | air |  |
| 5 | 39.495 | 1.6 | 1.5247 / 56.2 | asphere |
| 6 | 19.532 | 17.4 | air | asphere |
| 7 | -59.155 | 5.2 | 1.8042 / 46.5 |  |
| 8 | -118.792 | 0.3 | air |  |
| 9 | 319.148 | 4.2 | 1.7174 / 29.5 |  |
| 10 | -89.771 | 1.1 | air |  |
| 11 | -64.737 | 5.6 | 1.7128 / 52.7 |  |
| 12 | 37.092 | 1.8 | air |  |
| 13 | 35.324 | 15 | 1.6961 / 31.4 |  |
| 14 | -104.779 | d14 | air |  |
| 15 | 25.978 | 1.5 | 1.7725 / 49.6 |  |
| 16 | 14.988 | 2.3 | air |  |
| 17 | 29.227 | 6 | 1.7706 / 24.8 |  |
| 18 | 3486.594 | 1.5 | air |  |
| 19 | -37.353 | 10.2 | 1.497 / 81.6 |  |
| 20 | -20.357 | d20 | air |  |
| 21 | infinity | 2.9 | air |  |
| 22 | -18.854 | 1.5 | 1.834 / 37.3 |  |
| 23 | -227.742 | 0.3 | air |  |
| 24 | 22.339 | 5 | 1.497 / 81.6 |  |
| 25 | -29.173 | 0.6 | air |  |
| 26 | 34.431 | 1.5 | 1.9229 / 20.9 |  |
| 27 | 18.496 | 0.3 | air |  |
| 28 | 18.02 | 8.7 | 1.5168 / 64.2 |  |
| 29 | -25 | 24 | air | asphere |
| 30 | infinity | 1.1 | 1.516798 / 64.1983 | plane plate |
| 31 | infinity | d31 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.2775E-05 | -5.1918E-09 | 6.0442E-14 | 1.2162E-15 | -4.8639E-19 | 6.1646E-23 | 2.1296E-28 | -1.4476E-32 | 6.2875E-36 |
| 2 | -3.42446 | -4.3475E-06 | 3.68E-08 | -3.4962E-11 | 3.1062E-14 | -6.1804E-17 | 6.8033E-20 | -1.3374E-23 | 1.4743E-27 | 3.0334E-32 |
| 5 | 0 | 5.7978E-06 | 7.8597E-10 | -1.2161E-11 | -7.8574E-15 | 6.6198E-19 | 3.8943E-20 | -7.0435E-24 | 1.8022E-26 | 6.3585E-29 |
| 6 | 0.00194 | 2.1782E-05 | -6.6729E-08 | -6.139E-11 | -1.2416E-13 | -1.4161E-17 | 1.0667E-18 | -3.538E-22 | 5.2031E-24 | -2.4273E-26 |
| 29 | -2.23382 | 3.7197E-05 | 3.7704E-07 | -2.1106E-09 | 1.5193E-11 | -8.4355E-16 | 4.0753E-21 | -1.1916E-25 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.79 | mm | 0.127 | printed | Table 9 |
| f_2 | focal length | position 2 | 5.79 | mm | 0.127 | printed | Table 9 |
| f_3 | focal length | position 3 | 5.79 | mm | 0.127 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: chosen by ray tracing. With the stop at this surface the picture is sharp over the whole
  field at every position.
- The rays that reach the display are not parallel to the axis: the lens is sharp up to the edge of
  the picture if the exit pupil lies about 80 mm in front of the display (found by ray tracing). The
  printed focal length is the nominal one; it changes by about 1 % with focusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
