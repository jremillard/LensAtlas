# Infrared projection lens, 3 elements, 4.99 mm, f/2.9

- lens: US11009679B2/embodiment-5
- source: US11009679B2
- example: Embodiment 5, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.99
- f_number: 2.9
- half_field_deg: 5.775
- wavelength_um: 0.94
- reading: AI

## Description

An infrared projection lens by Newmax Technology from the patent "Three-piece infrared single
wavelength projection lens system". It has 3 elements with 6 aspheric surfaces. The focal length is
4.99 mm at f/2.9, with a half field of 5.775 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 um, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 700 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.775 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.475 | air |  |
| 2 | infinity | -0.475 | air | stop |
| 3 | 0.95 | 0.729 | 1.6125 / 24 | asphere |
| 4 | 6.244 | 0.688 | air | asphere |
| 5 | -1.054 | 0.25 | 1.6125 / 24 | asphere |
| 6 | 0.671 | 0.592 | air | asphere |
| 7 | -1.931 | 0.708 | 1.6125 / 24 | asphere |
| 8 | -0.747 | 0.542 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.2742 | 1.3875E-02 | 5.2786E-02 | -6.5696E-01 | 2.9206E+00 | -6.0432E+00 | 6.1794E+00 | -2.5428E+00 |
| 4 | -169.11 | 1.3776E-01 | -2.029E-01 | 2.7933E-01 | 4.3081E-01 | -2.8168E+00 | 4.1303E+00 | -2.1983E+00 |
| 5 | -34.863 | -2.7815E+00 | 3.8359E+01 | -6.6769E+02 | 8.284E+03 | -6.438E+04 | 2.7203E+05 | -4.72E+05 |
| 6 | 1.3533 | 2.1378E+00 | -1.3383E+01 | -1.5477E+02 | 9.0302E+03 | -1.4189E+05 | 9.9128E+05 | -2.6E+06 |
| 7 | -104.2 | -1.6499E+00 | 1.4976E+01 | -1.4123E+02 | 8.9439E+02 | -3.458E+03 | 7.1314E+03 | -5.8773E+03 |
| 8 | -1.6517 | -6.0543E-01 | 1.9897E+00 | -1.2642E+01 | 3.8353E+01 | -6.1002E+01 | 3.7651E+01 | -7.5E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.99 | mm | 0.0249 | printed | Table 9 and 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the patent calls this an infrared lens for a single wavelength but does not name it.
  The table prints indices at the d line (1.636). The printed focal lengths of the single elements
  do not fit these: over all embodiments they give 1.6125 for 1.636. The indices fit plastics at
  about 0.94 um. The lens is written with these calculated indices; with them the printed focal
  length and image distance agree and the lens is sharper.
- The table was read by an AI from the text of the patent and traced before it was taken.
