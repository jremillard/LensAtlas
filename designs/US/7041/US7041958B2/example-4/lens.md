# Camera lens, 4 elements, 6 mm, f/2.9

- lens: US7041958B2/example-4
- source: US7041958B2
- example: Numerical example 4 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 2.9
- half_field_deg: 30.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Lens system and image-taking apparatus
having the same". It has 4 elements and 2 aspheric surfaces. The focal length is 6 mm at f/2.9, with
a half field of 30.6 degrees.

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
- Half field: 30.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.37 | 0.5 | 1.48749 / 70.2 | element 1 |
| 2 | 4 | 3.04 | air |  |
| 3 | infinity | -0.1 | air | stop |
| 4 | 3.787 | 1.25 | 2.0033 / 28.3 | element 2 |
| 5 | -12.332 | 0.2 | air |  |
| 6 | -4.923 | 0.5 | 1.92286 / 18.9 | element 3 |
| 7 | 5.856 | 0.2 | air |  |
| 8 | -8.372 | 1.11 | 1.7725 / 46.6 | element 4, asphere |
| 9 | -3.00384 | 6.114794 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -119.469 | -2.60271E-02 | 9.54817E-03 | 0 | 0 |
| 9 | -6.84479 | -2.87538E-02 | 6.67046E-03 | -6.94599E-04 | 1.91999E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.024 | printed | Numerical example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Tables 4 and 5 of the patent print the same lens with small differences. The radius of surface 9
  is -3.094 or -8.004 in the lens tables and -3.00384 in both tables of the aspheric surfaces, which
  is used.
- The radius of surface 5 (-12.332, not -12.832) and the conic constant of surface 9 (-6.84479, not
  -5.84479) are taken from example 5: only with them do the focal length and the sharpness agree.
- The table was read by an AI from the text of the patent and traced before it was taken.
