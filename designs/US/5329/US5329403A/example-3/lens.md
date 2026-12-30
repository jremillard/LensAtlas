# Document scanner lens, 2 aspheric elements, f/5.6, scaled to a focal length of 1, example 3, f/5.6

- lens: US5329403A/example-3
- source: US5329403A
- example: Numerical value example 3 in text.md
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

- Object at a distance of 9.9184 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0722 | air | stop |
| 2 | -0.5565 | 0.301 | 1.58313 / 59.4 | element 1, asphere |
| 3 | -0.2751 | 0.3833 | air | asphere |
| 4 | -29.13 | 0.1196 | 1.5852 / 30.6 | element 2 |
| 5 | 0.6229 | 0.6280054 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1 | -1.239E+01 | -1.607E+02 | -9.79E+03 | 1.712E+05 |
| 3 | 0 | 1.925E+00 | 1.524E+01 | -2.177E+02 | 6.528E+03 |
| 5 | 0 | -1.45E+00 | 3.374E+00 | 2.082E+00 | -9.327E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.006 | printed | Numerical value example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is scaled to a focal length of 1; in use it is about 29 mm.
- The stop lies D0 in front of the lens.
- The patent prints the magnification -0.112 but not the object distance. It is calculated here from
  the table. A cover glass 0.024 thick (index 1.52) in front of the image is left out, since its
  place is not printed.
- R01, R02 and R04 in the table are radii of reference spheres, not of the surfaces.
- E of surface R4 is printed as -9.327 x 10^+2. Used here: -9.327 x 10^+1. As printed the light at
  the edge of the field spreads over 0.033; with the change it is 0.001 to 0.002, as in the other
  examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
