# Projection lens, 4 elements, 30.979 mm

- lens: US12607833B2/example-1
- source: US12607833B2
- example: Example 1, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.979
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Hyundai Mobis from a patent on lens systems for car headlamps. It has 4
elements and 4 aspheric surfaces. The focal length is 30.979 mm.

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
| 1 | 32.31 | 10.497 | 1.535 / 55.7 | element 1, asphere |
| 2 | 34.872 | 1 | air | asphere |
| 3 | 11.017 | 9.693 | 1.535 / 55.7 | element 2, asphere |
| 4 | 25.961 | 1.656 | air | asphere |
| 5 | 34.686 | 5.494 | 1.94594 / 18 | element 3 |
| 6 | 10.804 | 5.749 | air |  |
| 7 | 15.565 | 8.5 | 1.95375 / 32.3 | element 4 |
| 8 | 207.466 | 5.639 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | 0.7 | 1.6E-05 |
| 2 | -12.4 | -1.8E-05 |
| 3 | -0.6 | -6E-05 |
| 4 | 0 | 4.2E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.979 | mm | 0.124 | printed | lens table of Example 1 in text.md |
| f_e1 | focal length of element 1 |  | 338.578 | mm | 10.15734 | printed | table 1 |
| f_e2 | focal length of element 2 |  | 29.176 | mm | 0.292 | printed | table 1 |
| f_e3 | focal length of element 3 |  | -18.676 | mm | 0.187 | printed | table 1 |
| f_e4 | focal length of element 4 |  | 17.27 | mm | 0.173 | printed | table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light source sits at the image; the lens throws it to a far distance. The table is listed from
  the far side.
- The table prints 0.02 mm in the image row, a small shift of the light source. It is included in
  the last distance.
- Numerical aperture at the light source: 0.7.
- The table was read by an AI from the text of the patent and traced before it was taken.
