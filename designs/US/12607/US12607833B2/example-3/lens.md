# Projection lens, 4 elements, 30.57 mm

- lens: US12607833B2/example-3
- source: US12607833B2
- example: Example 3, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.57
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Hyundai Mobis from a patent on lens systems for car headlamps. It has 4
elements and 4 aspheric surfaces. The focal length is 30.57 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.248 | 11 | 1.535 / 55.7 | element 1, asphere |
| 2 | 116.64 | 6.309 | air | asphere |
| 3 | 20.787 | 12 | 1.437 / 95.1 | element 2 |
| 4 | -58.017 | 0.7 | air |  |
| 5 | -13.774 | 4 | 1.63494 / 24 | element 3, asphere |
| 6 | 2000 | 2.175 | air | asphere |
| 7 | 16.077 | 9.86 | 2.00069 / 25.5 | element 4 |
| 8 | 32.076 | 6.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | 0.14 | -2.3E-06 |
| 2 | -10 | 7.61E-06 |
| 5 | -10 | 1.66E-04 |
| 6 | -10 | 5.72E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.57 | mm | 0.122 | printed | lens table of Example 3 in text.md |
| f_e1 | focal length of element 1 |  | 60.732 | mm | 0.607 | printed | table 5 |
| f_e2 | focal length of element 2 |  | 36.721 | mm | 0.367 | printed | table 5 |
| f_e3 | focal length of element 3 |  | -21.528 | mm | 0.215 | printed | table 5 |
| f_e4 | focal length of element 4 |  | 24.621 | mm | 0.246 | printed | table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light source sits at the image; the lens throws it to a far distance. The table is listed from
  the far side.
- The table prints 0.015 mm in the image row, a small shift of the light source. It is included in
  the last distance.
- Numerical aperture at the light source: 0.64.
- The table was read by an AI from the text of the patent and traced before it was taken.
