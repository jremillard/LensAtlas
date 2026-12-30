# Document scanner lens, 2 aspheric elements, f/5.6, scaled to a focal length of 1, example 9, f/5.6

- lens: US5329403A/example-9
- source: US5329403A
- example: Numerical value example 9 in text.md
- type: document scanner lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 5.6
- half_field_deg: 24
- magnification: -0.112
- wavelength_um: 0.5876
- reading: AI

## Description

A document scanner lens by Canon Kabushiki Kaisha from the patent "Image reading lens". It has 2
elements and 3 aspheric surfaces. The focal length is 1 mm at f/5.6, with a half field of 24
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 9.8585 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0912 | air | stop |
| 2 | -0.4139 | 0.2285 | 1.58913 / 61.3 | element 1, asphere |
| 3 | -0.2502 | 0.389 | air | asphere |
| 4 | 2.3136 | 0.0924 | 1.5852 / 30.6 | element 2 |
| 5 | 0.5677 | 0.6758644 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1 | -1.818E+01 | -1.037E+02 | -2.577E+04 | 3.118E+03 |
| 3 | 0 | 1.231E+00 | -3.172E+00 | 1.638E+02 | -6.436E+03 |
| 5 | 0 | -1.548E+00 | 1.745E+00 | 8.324E+00 | -1.104E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.006 | printed | Numerical value example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is scaled to a focal length of 1; in use it is about 29 mm.
- The stop lies D0 in front of the lens.
- The patent prints the magnification -0.112 but not the object distance. It is calculated here from
  the table. A cover glass 0.024 thick (index 1.52) in front of the image is left out, since its
  place is not printed.
- R01, R02 and R04 in the table are radii of reference spheres, not of the surfaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
