# Zoom lens, 16 elements, 1 to 9.63 mm, f/2.88 to 3.58

- lens: US6392816B1/example-2
- source: US6392816B1
- example: Numerical example 2 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.63
- f_number: 2.88 to 3.58
- half_field_deg: 30.9 to 3.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable magnification optical system and
optical apparatus having the same". It has 16 elements and 2 aspheric surfaces. The focal length is
1 to 9.63 mm at f/2.88 to 3.58, with a half field of 30.9 to 3.55 degrees. The table gives 3
positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.88 | 30.9 | 0.16 | 4.54 | 0.38 | 1.35 | 0.8412434 |
| 2 | 5.11 | not given | not given | 3.48 | 1.22 | 1.14 | 0.58 | 0.8472938 |
| 3 | 9.63 | 3.58 | 3.55 | 4.41 | 0.29 | 0.74 | 0.99 | 0.8528327 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.634 | 0.25 | 1.84666 / 23.8 | element 1 |
| 2 | 5.478 | 0.96 | 1.48749 / 70.2 | element 2 |
| 3 | -33.876 | 0.04 | air |  |
| 4 | 4.654 | 0.56 | 1.696797 / 55.5 | element 3 |
| 5 | 13.134 | d5 | air |  |
| 6 | 10.939 | 0.14 | 1.882997 / 40.8 | element 4 |
| 7 | 1.267 | 0.64 | air |  |
| 8 | -6.253 | 0.13 | 1.696797 / 55.5 | element 5 |
| 9 | 13.21 | 0.09 | air |  |
| 10 | 2.009 | 0.5 | 1.84666 / 23.8 | element 6 |
| 11 | -14 | 0.13 | 1.834 / 37.2 | element 7 |
| 12 | 2.797 | d12 | air |  |
| 13 | infinity | 0.48 | air | stop |
| 14 | 5.174 | 0.36 | 1.696797 / 55.5 | element 8 |
| 15 | -3.972 | 0.13 | air |  |
| 16 | 4.479 | 0.39 | 1.583126 / 59.4 | element 9 |
| 17 | -1.974 | 0.11 | 1.84666 / 23.8 | element 10 |
| 18 | -6.598 | d18 | air |  |
| 19 | -2.69 | 0.34 | 1.761821 / 26.5 | element 11, asphere |
| 20 | -1.423 | 0.13 | 1.603112 / 60.6 | element 12 |
| 21 | 3.664 | d21 | air |  |
| 22 | 4.531 | 0.52 | 1.58313 / 59.4 | element 13 |
| 23 | -2.178 | 0.04 | air | asphere |
| 24 | 4.759 | 0.45 | 1.603112 / 60.6 | element 14 |
| 25 | -2.921 | 0.11 | 1.84666 / 23.8 | element 15 |
| 26 | 7.722 | 0.54 | air |  |
| 27 | infinity | 0.54 | 1.51633 / 64.2 | element 16 |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 1.21517 | 4.91283E-03 | 8.74225E-03 | -1.50659E-02 |
| 23 | -1.13285 | 1.05455E-02 | -1.72003E-04 | -1.0595E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.05 | printed | Numerical example 2 in text.md |
| f_2 | focal length | position 2 | 5.11 | mm | 0.05 | printed | Numerical example 2 in text.md |
| f_3 | focal length | position 3 | 9.63 | mm | 0.05 | printed | Numerical example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 2.178 for the radius of surface 23. The minus sign is lost: with -2.178 all
  three focal lengths follow, the image stays in one place and the light is sharp over the whole
  field.
- The longest focal length is 9.588 by the table, 0.4 percent less than printed.
- All lengths are given for a shortest focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
