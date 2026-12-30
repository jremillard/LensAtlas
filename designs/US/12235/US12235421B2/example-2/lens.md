# Wide-angle lens, 11 elements, 26.62 mm, f/1.44

- lens: US12235421B2/example-2
- source: US12235421B2
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.62
- f_number: 1.44
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Canon from a patent on optical systems. It has 11 elements and 3 aspheric
surfaces. The focal length is 26.62 mm at f/1.44, with a half field of 39.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.621 | 2.26 | 1.58267 / 46.4 | element 1 |
| 2 | 25.462 | 8.91 | air |  |
| 3 | 47.11 | 11.19 | 2.001 / 29.1 | element 2 |
| 4 | -104.87 | 1.84 | 1.54072 / 47.2 | element 3 |
| 5 | 19.669 | 12.95 | air |  |
| 6 | -29.712 | 2 | 1.60342 / 38 | element 4 |
| 7 | 26.908 | 12 | 1.7725 / 49.6 | element 5 |
| 8 | -38.784 | 0.4 | air |  |
| 9 | 43.881 | 7.08 | 1.76802 / 49.2 | element 6, asphere |
| 10 | -93.453 | 0.4 | air | asphere |
| 11 | 175.819 | 2 | 1.85478 / 24.8 | element 7 |
| 12 | 42.301 | 6.98 | air |  |
| 13 | infinity | 15.13 | air |  |
| 14 | -24.621 | 2 | 1.69895 / 30.1 | element 8 |
| 15 | -42.889 | 0.27 | air |  |
| 16 | 254.901 | 6 | 1.497 / 81.5 | element 9 |
| 17 | -35.061 | 7.48 | air |  |
| 18 | -99.313 | 4 | 1.5311 / 55.9 | element 10, asphere |
| 19 | -40.599 | 0.5 | air |  |
| 20 | 42.567 | 8.57 | 1.497 / 81.5 | element 11 |
| 21 | 303.803 | 20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | 4.42691E-07 | -7.15232E-09 | 3.90599E-11 |
| 10 | 0 | 4.53281E-06 | -8.69501E-09 | 5.39734E-11 |
| 18 | 0 | -6.49149E-06 | -1.15124E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.62 | mm | 0.106 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 20 | mm | 0.08 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A minus sign of the radii of surfaces 10 and 18 has become a point in the text of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
