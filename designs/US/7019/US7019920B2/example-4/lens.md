# Phone camera lens, 2 elements, 2.13 mm, f/2.8

- lens: US7019920B2/example-4
- source: US7019920B2
- example: Example 4, FIG. 7
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.13
- f_number: 2.8
- half_field_deg: 31.8
- wavelength_um: 0.5876
- reading: AI

## Description

A very small lens of two plastic elements for the camera of a mobile phone, with the stop in front
and a flat glass over the sensor. By Olympus, from the patent "Image-formation optical system, and
imaging system incorporating the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | air | stop |
| 2 | 1.054 | 0.6 | 1.52542 / 55.78 | asphere |
| 3 | 0.79 | 0.12 | air | asphere |
| 4 | 0.84 | 0.7 | 1.52542 / 55.78 | asphere |
| 5 | 775.61 | 0.5 | air | asphere |
| 6 | infinity | 0.8 | 1.51633 / 64.14 | cover glass |
| 7 | infinity | 0.236546 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -11.511 | 7.54971E-01 | -7.95057E-01 | 0 | 0 |
| 3 | -0.105 | -1.05944E+00 | 2.1635E+00 | -2.71586E+00 | 0 |
| 4 | -0.967 | -4.55844E-01 | 7.32458E-01 | -5.96144E-01 | 0 |
| 5 | 0 | 3.20342E-01 | -2.22169E-01 | 1.83316E-01 | -1.82727E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.13 | mm | 0.00852 | printed | text for Example 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
