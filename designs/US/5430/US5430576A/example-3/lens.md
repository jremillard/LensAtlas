# Zoom lens, 7 elements, 1 to 5.61 mm, f/1.85 to 2.65

- lens: US5430576A/example-3
- source: US5430576A
- example: Example 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.61
- f_number: 1.85 to 2.65
- half_field_deg: 25.9 to 4.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focus type zoom lens". It has 7 elements
and 6 aspheric surfaces. The focal length is 1 to 5.61 mm at f/1.85 to 2.65, with a half field of
25.9 to 4.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d11 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 25.9 | 0.26 | 2.24 | 0.79 | 0.9967583 |
| 2 | 2.67 | not given | not given | 1.53 | 0.96 | 0.38 | 1.405899 |
| 3 | 5.61 | 2.65 | 4.9 | 2.29 | 0.21 | 0.8 | 0.9774793 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.4486 | 0.1492 | 1.80518 / 25.4 | element 1 |
| 2 | 3.6375 | 0.1089 | air |  |
| 3 | 2.0518 | 0.6715 | 1.60311 / 60.7 | element 2, asphere |
| 4 | -5.2749 | d4 | air | asphere |
| 5 | -2.1595 | 0.0895 | 1.7725 / 49.6 | element 3, asphere |
| 6 | 0.7046 | 0.2761 | air | asphere |
| 7 | 1.6471 | 0.2537 | 1.84666 / 23.9 | element 4 |
| 8 | 5.9875 | d8 | air |  |
| 9 | infinity | 0.18 | air | stop |
| 10 | 1.5668 | 0.4029 | 1.51633 / 64.1 | element 5, asphere |
| 11 | -22.025 | d11 | air |  |
| 12 | 2.8928 | 0.0895 | 1.84666 / 23.9 | element 6 |
| 13 | 1.2741 | 0.0179 | air |  |
| 14 | 1.4631 | 0.5372 | 1.60311 / 60.7 | element 7 |
| 15 | -2.3704 | 0.5969 | air | asphere |
| 16 | infinity | 0.8357 | 1.51633 / 64.1 | plate |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.10972E-02 | 1.80918E-03 | -1.5607E-03 |
| 4 | 0 | 9.44629E-03 | 2.15273E-03 | -1.18989E-03 |
| 5 | 0 | -4.1394E-03 | 3.37476E-01 | -3.78685E-01 |
| 6 | 0 | -5.22098E-01 | 4.5633E-01 | -1.8005E+00 |
| 10 | 0 | -6.1807E-02 | 2.22474E-02 | -2.95458E-02 |
| 15 | 0 | 9.1957E-03 | 2.39737E-02 | -7.6245E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 2.67 | mm | 0.013 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 5.61 | mm | 0.0224 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a shortest focal length of 1.
- The first zoom value of D4 is printed as 2.26. Used here: 0.26. The sum of D4 and D8 is 2.50 at
  the other two positions, and with 0.26 the focal length is 1.
- The aspheric coefficient B of surface 3 is printed as 1.10972e-2. Used here: -1.10972e-2. With it
  the light on the axis is sharp at all three positions; without it the edge ray at the longest
  focal length misses by half the focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
