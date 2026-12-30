# Document scanner lens, 2 aspheric elements, f/5.6, scaled to a focal length of 1, example 8, f/5.6

- lens: US5329403A/example-8
- source: US5329403A
- example: Numerical value example 8 in text.md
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

- Object at a distance of 9.9073 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0951 | air | stop |
| 2 | -0.388 | 0.2032 | 1.58913 / 61.3 | element 1, asphere |
| 3 | -0.2363 | 0.4081 | air | asphere |
| 4 | -4.6258 | 0.0748 | 1.5852 / 30.6 | element 2 |
| 5 | 0.8102 | 0.6470416 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1 | -2.239E+01 | -2.173E+02 | -2.532E+04 | -8.663E+05 |
| 3 | 0 | 6.923E-01 | -4.991E+01 | 1.866E+03 | -5.144E+03 |
| 5 | 0 | -9.441E-01 | 5.833E+00 | -5.281E+01 | 2.17E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.006 | printed | Numerical value example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is scaled to a focal length of 1; in use it is about 29 mm.
- The stop lies D0 in front of the lens.
- The patent prints the magnification -0.112 but not the object distance. It is calculated here from
  the table. A cover glass 0.024 thick (index 1.52) in front of the image is left out, since its
  place is not printed.
- R01, R02 and R04 in the table are radii of reference spheres, not of the surfaces.
- B of surface R2 is printed as 6.923 x 10^+1. Used here: 6.923 x 10^-1. As printed the light does
  not come to a focus; with the change the axis rays meet within 0.012 at f/5.6.
- There is another misprint: with the printed values some rays at 24 degrees are lost. A plus sign
  for E of surface R1 (printed as -8.663 x 10^+5) makes the spots eight times smaller, but they stay
  ten times larger than in the other examples. The printed value is kept.
- The table was read by an AI from the text of the patent and traced before it was taken.
