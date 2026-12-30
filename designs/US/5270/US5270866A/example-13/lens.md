# Zoom lens, 8 elements, 36 to 66.6 mm, f/3.6 to 5.6

- lens: US5270866A/example-13
- source: US5270866A
- example: Example 13 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 66.6
- f_number: 3.6 to 5.6
- half_field_deg: 31 to 18.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 8 elements and 2
aspheric surfaces. The focal length is 36 to 66.6 mm at f/3.6 to 5.6, with a half field of 31 to
18.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent also gives a term in r² (A2) for some surfaces, which changes the focal length: it
  counts in all focal lengths.
- The patent marks the even terms with A, B, C and the odd ones (r³, r⁵, r⁷ and r⁹) with A', B', C',
  D' (examples 7 to 14), or with a and b (examples 15 to 17). The formula itself is only a picture
  in the text; this order gives the printed focal lengths.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 31 | 20.963 | 11.704 | 11.21008 |
| 2 | 55 | not given | not given | 10.783 | 6.959 | 26.08838 |
| 3 | 66.6 | 5.6 | 18.1 | 5.33 | 6.523 | 31.95273 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1042.62 | 1.73 | 1.744 / 44.7 | element 1 |
| 2 | 20.45 | 1.46 | air | asphere |
| 3 | 20.13 | 4.35 | 1.72825 / 28.5 | element 2 |
| 4 | 47.39 | d4 | air |  |
| 5 | 21.57 | 2.83 | 1.51633 / 64.1 | element 3 |
| 6 | -84.83 | 0.15 | air |  |
| 7 | 15.78 | 2.78 | 1.51633 / 64.1 | element 4 |
| 8 | 110.63 | 0.62 | air |  |
| 9 | -68.35 | 4.47 | 1.80518 / 25.4 | element 5 |
| 10 | 16.15 | 0.7 | air |  |
| 11 | 43.51 | 1.73 | 1.72825 / 28.5 | element 6 |
| 12 | -36.25 | 1.21 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -29.14 | 4.62 | 1.58347 / 30.2 | element 7 |
| 15 | -16.62 | 3.68 | air | asphere |
| 16 | -11.64 | 1.33 | 1.60311 / 60.7 | element 8 |
| 17 | -63.11 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 5.346E-06 | 9.493E-09 | 2.747E-11 | 1.128E-13 |
| 15 | 0 | -1.635E-05 | 8.199E-08 | -6.834E-10 | -1.265E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 13 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | Example 13 in text.md |
| f_3 | focal length | position 3 | 66.6 | mm | 0.266 | printed | Example 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints "D9 = -68.35" and "D14 = -29.14"; these are R9 and R14.
- The table was read by an AI from the text of the patent and traced before it was taken.
