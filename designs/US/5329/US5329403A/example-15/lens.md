# Document scanner lens, 2 aspheric elements, f/5.6, scaled to a focal length of 1, example 15, f/5.6

- lens: US5329403A/example-15
- source: US5329403A
- example: Numerical value example 15 in text.md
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

- Object at a distance of 9.9482 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0789 | air | stop |
| 2 | -0.4724 | 0.212 | 1.6935 / 53.3 | element 1, asphere |
| 3 | -0.2735 | 0.3812 | air | asphere |
| 4 | -0.8732 | 0.0752 | 1.586 / 31 | element 2 |
| 5 | 2.3425 | 0.660793 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1 | -1.894E+01 | 1.244E+02 | -4.576E+04 | 2.235E+05 |
| 3 | 0 | -1.276E+00 | -5.414E+01 | 1.194E+03 | -4.24E+04 |
| 5 | 0 | 6.238E-01 | -1.344E+00 | -1.004E+01 | 1.541E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.006 | printed | Numerical value example 15 in text.md |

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
