# Infrared projection lens, 3 elements, 4.8 mm, f/2.8

- lens: US11009679B2/embodiment-4
- source: US11009679B2
- example: Embodiment 4, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.8
- f_number: 2.8
- half_field_deg: 5.995
- wavelength_um: 0.94
- reading: AI

## Description

An infrared projection lens by Newmax Technology from the patent "Three-piece infrared single
wavelength projection lens system". It has 3 elements with 6 aspheric surfaces. The focal length is
4.8 mm at f/2.8, with a half field of 5.995 degrees.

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
- Half field: 5.995 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.479 | air |  |
| 2 | infinity | -0.479 | air | stop |
| 3 | 0.921 | 0.74 | 1.6125 / 24 | asphere |
| 4 | 6.376 | 0.61 | air | asphere |
| 5 | -0.99 | 0.25 | 1.6125 / 24 | asphere |
| 6 | 0.73 | 0.606 | air | asphere |
| 7 | -2.318 | 0.754 | 1.6125 / 24 | asphere |
| 8 | -0.792 | 0.544 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.28762 | 1.3589E-02 | 1.2126E-01 | -7.3627E-01 | 2.8705E+00 | -5.9017E+00 | 6.3347E+00 | -2.7556E+00 |
| 4 | -146.22 | 1.6193E-01 | -1.9416E-01 | 2.3439E-01 | 3.5854E-01 | -2.6531E+00 | 4.3969E+00 | -2.784E+00 |
| 5 | -28.281 | -2.7394E+00 | 3.8785E+01 | -6.7499E+02 | 8.2993E+03 | -6.4278E+04 | 2.7238E+05 | -4.75E+05 |
| 6 | 2.7667 | 1.1642E+00 | -4.2362E+00 | -2.6773E+02 | 8.7323E+03 | -1.371E+05 | 1.0155E+06 | -2.93E+06 |
| 7 | -170.85 | -1.5475E+00 | 1.4958E+01 | -1.4428E+02 | 8.9714E+02 | -3.4259E+03 | 7.1886E+03 | -6.1517E+03 |
| 8 | -1.6623 | -5.5562E-01 | 2.1309E+00 | -1.2893E+01 | 3.8135E+01 | -6.0214E+01 | 3.98E+01 | -2.0552E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.8 | mm | 0.024 | printed | Table 7 and 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the patent calls this an infrared lens for a single wavelength but does not name it.
  The table prints indices at the d line (1.636). The printed focal lengths of the single elements
  do not fit these: over all embodiments they give 1.6125 for 1.636. The indices fit plastics at
  about 0.94 um. The lens is written with these calculated indices; with them the printed focal
  length and image distance agree and the lens is sharper.
- The table was read by an AI from the text of the patent and traced before it was taken.
