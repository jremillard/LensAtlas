# Camera lens, 4 elements, 6.55 mm, f/2.9

- lens: US7041958B2/example-2
- source: US7041958B2
- example: Numerical example 2 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.55
- f_number: 2.9
- half_field_deg: 28.45
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Lens system and image-taking apparatus
having the same". It has 4 elements and 2 aspheric surfaces. The focal length is 6.55 mm at f/2.9,
with a half field of 28.45 degrees.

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
- Half field: 28.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.864 | 0.5 | 1.48749 / 70.2 | element 1 |
| 2 | 4 | 1.68 | air |  |
| 3 | infinity | 0.75 | air | stop |
| 4 | 5.072 | 1.67 | 2.0033 / 28.3 | element 2 |
| 5 | -10.728 | 0.39 | air |  |
| 6 | -4.555 | 0.5 | 1.92286 / 18.9 | element 3 |
| 7 | 7.708 | 0.38 | air |  |
| 8 | -73.83 | 1.77 | 1.76802 / 49.2 | element 4, asphere |
| 9 | -3.593 | 7.149128 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -12531.7 | -3.7654E-03 | 1.02542E-03 | 0 | 0 |
| 9 | -6.46259 | -1.54129E-02 | 2.31105E-03 | -3.06474E-04 | 2.83489E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.55 | mm | 0.0262 | printed | Numerical example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
