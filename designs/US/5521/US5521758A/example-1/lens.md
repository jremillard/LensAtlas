# Zoom lens with image stabilization, 11 elements, 1 to 9.46 mm

- lens: US5521758A/example-1
- source: US5521758A
- example: Example 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.46
- f_number: 1.85 to 2.6
- half_field_deg: 26.6 to 3.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable-magnification optical system capable
of image stabilization". It has 11 elements and 2 aspheric surfaces. The focal length is 1 to 9.46
mm at f/1.85 to 2.6, with a half field of 26.6 to 3.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d17 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 26.6 | 0.06 | 3.14 | 1.21 | 0.9249443 |
| 2 | 3.92 | not given | not given | 2.08 | 1.12 | 0.51 | 1.620583 |
| 3 | 9.46 | 2.6 | 3.05 | 2.95 | 0.25 | 1.24 | 0.9093377 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2659 | 1.58313 / 59.4 | element 1 |
| 2 | infinity | 0.31 | air | asphere |
| 3 | 5.9024 | 0.2347 | 1.80518 / 25.4 | element 2 |
| 4 | 3.0011 | 1.0169 | 1.6228 / 57.1 | element 3 |
| 5 | 19.0117 | 0.0313 | air |  |
| 6 | 3.8646 | 0.5632 | 1.7725 / 49.6 | element 4 |
| 7 | 12.5153 | 0.29 | air |  |
| 8 | infinity | d8 | air |  |
| 9 | 10.3513 | 0.1095 | 1.7725 / 49.6 | element 5 |
| 10 | 1.1593 | 0.37 | air |  |
| 11 | -2.7567 | 0.1095 | 1.6968 / 55.5 | element 6 |
| 12 | 1.5665 | 0.1721 | air |  |
| 13 | 1.9293 | 0.2659 | 1.84666 / 23.8 | element 7 |
| 14 | 8.9728 | d14 | air |  |
| 15 | infinity | 0.1721 | air | stop |
| 16 | 2.3868 | 0.438 | 1.58313 / 59.4 | element 8, asphere |
| 17 | -7.6694 | d17 | air |  |
| 18 | 2.4818 | 0.0939 | 1.84666 / 23.8 | element 9 |
| 19 | 1.2043 | 0.4693 | 1.51633 / 64.2 | element 10 |
| 20 | -10.0064 | 0.0235 | air |  |
| 21 | -55.3935 | 0.2659 | 1.60311 / 60.7 | element 11 |
| 22 | -3.7088 | 0.6258 | air |  |
| 23 | infinity | 0.7822 | 1.51633 / 64.2 | plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.56712E-04 | 0 | 0 | 0 |
| 16 | 3.25725 | -5.52222E-02 | -4.0601E-03 | -1.53076E-02 | -6.58462E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 3.92 | mm | 0.022 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 9.46 | mm | 0.0378 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a shortest focal length of 1.
- This lens can shift its picture against camera shake: one part of the first lens unit is tilted.
  The table is for the untilted lens.
- The aspheric coefficients of the third group are printed for surface 17. Used here: surface 16,
  where example 3 has nearly the same ones. There the light on the axis is sharp at all three
  positions; on surface 17 it is not.
- The table was read by an AI from the text of the patent and traced before it was taken.
