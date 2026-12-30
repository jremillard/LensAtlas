# Camera lens, 4 elements, 6.6 mm, f/2.9

- lens: US7041958B2/example-6
- source: US7041958B2
- example: Numerical example 6 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.6
- f_number: 2.9
- half_field_deg: 31.95
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Lens system and image-taking apparatus
having the same". It has 4 elements and 2 aspheric surfaces. The focal length is 6.6 mm at f/2.9,
with a half field of 31.95 degrees.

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
- Half field: 31.95 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.462 | 0.5 | 1.48749 / 70.2 | element 1 |
| 2 | 4 | 1.7 | air |  |
| 3 | infinity | 0.04 | air | stop |
| 4 | 4.577 | 1.53 | 2.0033 / 28.3 | element 2 |
| 5 | -9.8 | 0.29 | air |  |
| 6 | -4.07 | 0.5 | 1.92286 / 18.9 | element 3 |
| 7 | 10.467 | 0.4 | air |  |
| 8 | -10.531 | 1.07 | 1.7725 / 49.6 | element 4, asphere |
| 9 | -3.049 | 6.835276 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -158.116 | -1.64652E-02 | 4.66597E-03 | 0 | 0 |
| 9 | -6.44016 | -2.5673E-02 | 4.70902E-03 | -6.20952E-04 | 1.23686E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.6 | mm | 0.0264 | printed | Numerical example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
