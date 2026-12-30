# Wide-angle lens, 11 elements, 26.79 mm, f/1.44

- lens: US12235421B2/example-1
- source: US12235421B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.79
- f_number: 1.44
- half_field_deg: 38.93
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Canon from a patent on optical systems. It has 11 elements and 2 aspheric
surfaces. The focal length is 26.79 mm at f/1.44, with a half field of 38.93 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.93 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 146.993 | 2.26 | 1.58267 / 46.4 | element 1 |
| 2 | 26.699 | 11.9 | air |  |
| 3 | 54.581 | 11.21 | 2.001 / 29.1 | element 2 |
| 4 | -95.421 | 1.84 | 1.54072 / 47.2 | element 3 |
| 5 | 22.307 | 15.32 | air |  |
| 6 | -29.242 | 2 | 1.60342 / 38 | element 4 |
| 7 | 39.731 | 12 | 1.7725 / 49.6 | element 5 |
| 8 | -34.655 | 0.4 | air |  |
| 9 | 55.986 | 7.42 | 1.76802 / 49.2 | element 6, asphere |
| 10 | -63.673 | 2 | 1.85478 / 24.8 | element 7 |
| 11 | 1660.234 | 11.85 | air |  |
| 12 | infinity | 10.02 | air |  |
| 13 | -30.789 | 2 | 1.69895 / 30.1 | element 8 |
| 14 | -47.478 | 0.27 | air |  |
| 15 | 76.544 | 6 | 1.497 / 81.5 | element 9 |
| 16 | -49.703 | 15.72 | air |  |
| 17 | -656.31 | 3 | 1.76802 / 49.2 | element 10, asphere |
| 18 | -159.856 | 0.5 | air |  |
| 19 | 39.375 | 6.05 | 1.497 / 81.5 | element 11 |
| 20 | 81.209 | 13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -1.95201E-07 | 5.56469E-10 | -1.84169E-12 |
| 17 | 0 | -8.55938E-06 | -3.88001E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.79 | mm | 0.107 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 13 | mm | 0.052 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
