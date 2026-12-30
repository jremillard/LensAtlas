# Camera lens, 6 elements, 36.77 mm, f/3.6

- lens: US4830474A/example-10
- source: US4830474A
- example: Example 10 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.77
- f_number: 3.6
- half_field_deg: 30.45
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Variable magnification optical system". It
has 6 elements and 1 aspheric surface. The focal length is 36.77 mm at f/3.6, with a half field of
30.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.35 | 2.44 | 1.7725 / 49.6 | element 1 |
| 2 | 76.74 | 0.92 | air |  |
| 3 | -49.13 | 1.29 | 1.62004 / 36.3 | element 2 |
| 4 | 23.66 | 1.74 | air |  |
| 5 | -75.67 | 3.88 | 1.7725 / 49.6 | element 3 |
| 6 | -25.57 | 1.77 | air |  |
| 7 | infinity | 2.35 | air | stop |
| 8 | 20.03 | 2.1 | 1.834 / 37.2 | element 4, asphere |
| 9 | -109.99 | 1.46 | air |  |
| 10 | -23.34 | 1.41 | 1.71736 / 29.5 | element 5 |
| 11 | 23.19 | 1.66 | air |  |
| 12 | -24.39 | 3.63 | 1.6935 / 53.2 | element 6 |
| 13 | -13.2 | 27.8443 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 8 | 0 | -1.172E-03 | -1.403E-05 | 6.496E-07 | 5.932E-10 | -4.268E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.77 | mm | 0.147 | printed | Example 10 in text.md |
| f_front | focal length of surfaces 1 to 6, the lens without its auxiliary lens |  | 80.2 | mm | 0.4 | printed | Example 10 in text.md, f_1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The coefficient a_2 is printed as +1.403D-5. With it, rays at the edge of the aperture miss the
  focus by 2.5 mm. With a minus sign the lens focuses like example 9, whose coefficients have the
  same signs. The focal length does not depend on it.
- Surfaces 1 to 6 are the master lens, which also works alone (longer focal length, f/5.6). The
  other surfaces are the auxiliary lens behind it.
- The table was read by an AI from the text of the patent and traced before it was taken.
