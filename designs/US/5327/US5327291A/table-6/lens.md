# Compact camera lens, 3 elements, f/10

- lens: US5327291A/table-6
- source: US5327291A
- example: Table 6
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 10
- half_field_deg: 26.1
- wavelength_um: 0.5876
- reading: AI

## Description

A short lens for simple cameras: a glass meniscus right in front of a plastic one, and a plastic
meniscus behind the stop that is hollow towards it. The first group is a thick, strongly curved
meniscus. All lengths are for a focal length of 1 mm and can be scaled. From the patent "Compact
objective lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number. The text prefers f/10 as the largest
  aperture, and the tables print none.
- Half field: 26.1 degrees. The table prints 52.2 degrees, the full angle: the text speaks of angles
  up to 62 degrees over the full diagonal.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.1659 | 0.0339 | 1.621 / 60.3 | glass |
| 2 | 0.207 | 0.0011 | air |  |
| 3 | 0.2092 | 0.0161 | 1.492 / 57.2 | plastic |
| 4 | 0.1511 | 0.0416 | air | asphere |
| 5 | infinity | 0.041 | air | stop |
| 6 | -0.5831 | 0.0218 | 1.586 / 29.9 | plastic |
| 7 | -0.3173 | 0.874 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 2.81E+01 | 2.34E-01 | 4.53E-04 | 2.25E-12 |
| 7 | 0 | -4.39E+00 | -8.77E+02 | -2.47E-02 | -4.89E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 6 |
| bf | back focal length |  | 0.874 | mm | 0.0034 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aspheric equation: the text names A, B, C and D as the terms of 4th, 6th, 8th and 10th order. K is
  zero, it says.
- **Doubtful values:** D of surface 4 is printed as 0.225 x 10^-11, while the other tables have
  about 0.25 x 10^+1. A plus sign and a digit may be wrong. It makes no difference: the term is far
  too small to matter.
- The table was read by an AI from the text of the patent and traced before it was taken.
