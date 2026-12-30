# Projection lens, 11 elements, 21.28778 mm, f/1.5

- lens: US6084719A/example-2
- source: US6084719A
- example: Numerical Example 2 in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.28778
- f_number: 1.5
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Projection lens". It has 11 elements
and 2 aspheric surfaces. The focal length is 21.28778 mm at f/1.5, with a half field of 40.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.655 | 4 | 1.49171 / 57.4 | element 1, asphere |
| 2 | 43.042 | 14.92 | air |  |
| 3 | 36.775 | 2.5 | 1.51633 / 64.1 | element 2 |
| 4 | 19.166 | 26.1 | air |  |
| 5 | -35.84 | 1.8 | 1.51633 / 64.1 | element 3 |
| 6 | 69.116 | 0.56 | air |  |
| 7 | 39.16 | 6.25 | 1.84666 / 23.8 | element 4 |
| 8 | -117.458 | 8.4 | air |  |
| 9 | infinity | 2.15 | air | stop |
| 10 | -240.4 | 4.8 | 1.834 / 37.2 | element 5 |
| 11 | -42.751 | 4.35 | air |  |
| 12 | -24.062 | 2 | 1.84666 / 23.8 | element 6 |
| 13 | 35.614 | 12.7 | 1.6968 / 55.5 | element 7 |
| 14 | -35.618 | 9.85 | air |  |
| 15 | 51.084 | 16.3 | 1.60311 / 60.6 | element 8 |
| 16 | -131.572 | 12.3 | air |  |
| 17 | 65.728 | 13.8 | 1.49171 / 57.4 | element 9, asphere |
| 18 | -53.45 | 2.6 | air |  |
| 19 | -40.268 | 2.5 | 1.51633 / 64.1 | element 10 |
| 20 | -81.745 | 0.2 | air |  |
| 21 | infinity | 4.9 | 1.49 / 58.6 | element 11 |
| 22 | infinity | 18.19747 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 6.385 | 2.625E-06 | -4.855E-10 | 3.267E-14 | 1.277E-16 |
| 17 | 3.481 | -5.925E-06 | 1.908E-10 | -3.366E-12 | -3.604E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.28778 | mm | 0.0852 | printed | Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is for an object at infinity. The patent prints no distance to the screen; the
  lens is sharpest over the field at a screen distance of about 0.8 to 1.5 m.
- Real rays at the edge of the field show that K is the usual conic constant, as printed.
- The text runs the lines of the asphere table together, for example "D = -3.366D- ... 12". The
  digits were put back in order.
- Checked with Table 1 of the patent: the calculated deviations of the chief ray at both plastic
  aspheres agree within 0.12 degrees with the printed angles.
- The table was read by an AI from the text of the patent and traced before it was taken.
