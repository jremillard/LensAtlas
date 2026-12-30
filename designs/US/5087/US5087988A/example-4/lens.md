# Zoom lens, 4 elements, 36.23 to 67.97 mm, f/4.6 to 6.9

- lens: US5087988A/example-4
- source: US5087988A
- example: Numerical Example 4 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.23 to 67.97
- f_number: 4.6 to 6.9
- half_field_deg: 30.85 to 17.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 4 elements and 1 aspheric
surface. The focal length is 36.23 to 67.97 mm at f/4.6 to 6.9, with a half field of 30.85 to 17.65
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d8 |
|---|---|---|---|---|---|---|
| 1 | 36.23 | 4.6 | 30.85 | 1.05 | 27.95 | 6.017042 |
| 2 | 50.72 | not given | not given | 2.45 | 12.58 | 31.03879 |
| 3 | 67.97 | 6.9 | 17.65 | 10.11 | 1.39 | 51.85542 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.35 | 3.06 | 1.497 / 81.6 | element 1 |
| 2 | -124.48 | d2 | air |  |
| 3 | infinity | 1.13 | air | stop |
| 4 | -10.94 | 2.32 | 1.64769 / 33.8 | element 2 |
| 5 | -42.26 | 3.65 | 1.71999 / 50.3 | element 3 |
| 6 | -11.38 | d6 | air | asphere |
| 7 | -40.44 | 1.1 | 1.497 / 81.6 | element 4 |
| 8 | 110.39 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 4.327E-05 | -2.724E-07 | 6.725E-08 | -1.892E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.23 | mm | 0.145 | printed | Numerical Example 4 in text.md |
| f_2 | focal length | position 2 | 50.72 | mm | 0.203 | printed | Numerical Example 4 in text.md |
| f_3 | focal length | position 3 | 67.97 | mm | 0.272 | printed | Numerical Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the F-number and the field only for the two ends, and no image distance.
- The iris stands in front of the second group and moves with it.
- The table prints R8 = -110.39. Used here: +110.39. Then the three focal lengths follow to 0.1 %;
  with the minus sign the longest is 46 mm instead of 68 mm. The other examples have a plus there,
  too.
- The table was read by an AI from the text of the patent and traced before it was taken.
