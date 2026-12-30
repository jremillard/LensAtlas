# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4477155A/embodiment-2
- source: US4477155A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic lens of the partial focusing
type". It has 5 elements and 1 aspheric surface. The focal length is 100 mm at f/2.8, with a half
field of 32 degrees.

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
- Half field: 32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.41 | 9.19 | 1.7725 / 49.6 | element 1 |
| 2 | 123.34 | 2.4 | air |  |
| 3 | -202.65 | 2.46 | 1.84666 / 23.9 | element 2 |
| 4 | 61.34 | 7.85 | air |  |
| 5 | 94.76 | 5.16 | 1.5927 / 35.3 | element 3 |
| 6 | -79.92 | 15.22 | air |  |
| 7 | -23.57 | 3.48 | 1.49171 / 57.4 | element 4 |
| 8 | -27.52 | 10.71 | air |  |
| 9 | -18.69 | 3.48 | 1.49171 / 57.4 | element 5, asphere |
| 10 | -23.55 | 35.72663 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 9 | 0 | -2.959E-03 | 5.234E-06 | -1.039E-05 | 2.228E-06 | -1.736E-07 | -1.146E-08 | 2.426E-09 | -1.286E-10 | 2.268E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the coefficients a1 to a5 for the even powers 2 to 10 and b1 to b4 for the odd
  powers 3 to 9. The printed focal length needs the term in r^2.
- The table was read by an AI from the text of the patent and traced before it was taken.
