# Camera lens, 4 elements, 100 mm, f/2.8

- lens: US4477155A/embodiment-1
- source: US4477155A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 29.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic lens of the partial focusing
type". It has 4 elements and 1 aspheric surface. The focal length is 100 mm at f/2.8, with a half
field of 29.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The asphere has a term in r^2 (A2) of its own beside the radius: the power of the surface comes
  from both.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.28 | 8.24 | 1.7725 / 49.6 | element 1 |
| 2 | 103.01 | 2.56 | air |  |
| 3 | -158.5 | 2.63 | 1.76182 / 26.6 | element 2 |
| 4 | 53.21 | 7.83 | air |  |
| 5 | 116.56 | 5.56 | 1.8061 / 40.9 | element 3 |
| 6 | -98.74 | 25.19 | air |  |
| 7 | -19.38 | 3.16 | 1.49171 / 57.4 | element 4, asphere |
| 8 | -27.27 | 44.82953 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 0 | -2.267E-04 | -2.668E-05 | 6.919E-06 | -6.168E-07 | 1.289E-08 | 3.376E-09 | -1.819E-10 | -4.863E-12 | 4.769E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the coefficients a1 to a5 for the even powers 2 to 10 and b1 to b4 for the odd
  powers 3 to 9. The printed focal length needs the term in r^2.
- The table was read by an AI from the text of the patent and traced before it was taken.
