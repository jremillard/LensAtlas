# Zoom lens for compact cameras, 9 elements, 31.31 to 147.41 mm, f/4.6 to 13.2

- lens: US6327099B1/example-4
- source: US6327099B1
- example: Numerical example 4, in text.md
- type: zoom lens for compact cameras
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 31.31 to 147.41
- f_number: 4.6 to 13.2
- half_field_deg: 28.85 to 6.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact cameras by Canon Kabushiki Kaisha from the patent "Zoom lens and optical
device having the same". It has 9 elements and 3 aspheric surfaces. The focal length is 31.31 to
147.41 mm at f/4.6 to 13.2, with a half field of 28.85 to 6.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d11 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 31.31 | 4.6 | 28.85 | 2 | 2 | 3.04 | 13.88 | 6.762007 |
| 2 | 69.42 | not given | not given | 12.17 | 5.06 | 10.08 | 6.84 | 28.11557 |
| 3 | 147.41 | 13.2 | 6.65 | 23.93 | 8.41 | 14.84 | 2.08 | 64.85361 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.942 | 2.77 | 1.563839 / 60.7 | element 1 |
| 2 | -458.941 | 0.32 | air |  |
| 3 | -81 | 1.2 | 1.846659 / 23.8 | element 2 |
| 4 | 75.003 | d4 | air |  |
| 5 | 156.08 | 1 | 1.6747 / 54.9 | element 3, asphere |
| 6 | 23.744 | 0.08 | air |  |
| 7 | 24.869 | 1.66 | 1.846659 / 23.8 | element 4 |
| 8 | 39.288 | 1.02 | air |  |
| 9 | 25.38 | 2.5 | 1.701536 / 41.2 | element 5 |
| 10 | -226.198 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -9.411 | 1 | 1.882997 / 40.8 | element 6 |
| 13 | -51.089 | 0.2 | air |  |
| 14 | 31.158 | 3.39 | 1.48749 / 70.2 | element 7 |
| 15 | -10.568 | 0.2 | air |  |
| 16 | 108.572 | 2.49 | 1.583126 / 59.4 | element 8 |
| 17 | -18.011 | d17 | air | asphere |
| 18 | -12.46 | 2.5 | 1.6747 / 54.9 | element 9, asphere |
| 19 | 134.96 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 2.96091E-06 | 5.72323E-08 | 3.83038E-09 | 6.4213E-11 |
| 17 | 0 | 1.0571E-04 | 8.0308E-07 | 1.95935E-08 | 3.36025E-11 |
| 18 | 0 | 1.13551E-04 | 2.1559E-07 | 5.61739E-09 | 3.96304E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.31 | mm | 0.125 | printed | Numerical example 4, in text.md |
| f_2 | focal length | position 2 | 69.42 | mm | 0.278 | printed | Numerical example 4, in text.md |
| f_3 | focal length | position 3 | 147.41 | mm | 0.59 | printed | Numerical example 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table does not print the variable space 11. It follows from the three printed focal lengths:
  space 11 and space 17 always add up to 16.92 mm (in example 2, where both are printed, the sum is
  also constant). The spaces of 3.04, 10.08 and 14.84 mm are calculated in this way.
- Examples 1 to 3 and 5 to 8 are left out: a variable space is missing there too or a number is
  misprinted, and the focal lengths do not follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
