# Zoom lens, 9 elements, 1 to 7.6 mm, f/2 to 2.261

- lens: US5546230A/example-1
- source: US5546230A
- example: Example 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 2 to 2.261
- half_field_deg: 25.8 to 3.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 3 aspheric
surfaces. The focal length is 1 to 7.6 mm at f/2 to 2.261, with a half field of 25.8 to 3.65
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d11 | d15 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 25.8 | 0.14 | 2.31 | 0.96 | 0.45 | 0.1342452 |
| 2 | 2.85 | not given | not given | 1.35 | 1.1 | 0.63 | 0.79 | 0.1215849 |
| 3 | 7.6 | 2.261 | 3.65 | 2.06 | 0.39 | 0.96 | 0.45 | 0.124442 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.861 | 0.14 | 1.84666 / 23.8 | element 1 |
| 2 | 1.885 | 0.96 | 1.6691 / 55.4 | element 2 |
| 3 | -11.441 | d3 | air | asphere |
| 4 | 6.177 | 0.069 | 1.883 / 40.8 | element 3 |
| 5 | 1.177 | 0.388 | air |  |
| 6 | -1.145 | 0.069 | 1.51633 / 64.2 | element 4 |
| 7 | 0.99 | 0.242 | 1.84666 / 23.8 | element 5 |
| 8 | 2.24 | d8 | air |  |
| 9 | infinity | 0.18 | air | stop |
| 10 | 1.185 | 0.604 | 1.58313 / 59.4 | element 6, asphere |
| 11 | 54.494 | d11 | air |  |
| 12 | 1.098 | 0.05 | 1.84666 / 23.8 | element 7 |
| 13 | 0.691 | 0.04 | air |  |
| 14 | 0.749 | 0.397 | 1.48749 / 70.2 | element 8 |
| 15 | -2.166 | d15 | air |  |
| 16 | -2.317 | 0.075 | 1.8061 / 33.3 | element 9, asphere |
| 17 | 16.737 | 0.377 | air |  |
| 18 | infinity | 0.604 | 1.51633 / 64.2 | plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.7388 | 6.012E-03 | -1.403E-04 | -1.777E-04 | 3.41E-05 |
| 10 | -0.275 | -7.594E-02 | 2.62E-03 | 2.379E-03 | -1.201E-02 |
| 16 | 0.9832 | -6.598E-02 | 1.253E-01 | 1.077E-01 | -1.117E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 2.85 | mm | 0.0114 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.039 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 5 is printed as -1.177. Used here: 1.177. Then all three focal lengths fit
  within 0.5 % and the image stays in place.
- Lengths are for a wide-angle focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
