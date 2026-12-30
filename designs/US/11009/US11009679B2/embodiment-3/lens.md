# Infrared projection lens, 3 elements, 5 mm, f/2.8

- lens: US11009679B2/embodiment-3
- source: US11009679B2
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5
- f_number: 2.8
- half_field_deg: 5.765
- wavelength_um: 0.94
- reading: AI

## Description

An infrared projection lens by Newmax Technology from the patent "Three-piece infrared single
wavelength projection lens system". It has 3 elements with 6 aspheric surfaces. The focal length is
5 mm at f/2.8, with a half field of 5.765 degrees.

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
- Half field: 5.765 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.479 | air |  |
| 2 | infinity | -0.479 | air | stop |
| 3 | 0.96 | 0.793 | 1.6125 / 24 | asphere |
| 4 | -100.005 | 0.573 | air | asphere |
| 5 | -0.833 | 0.25 | 1.6125 / 24 | asphere |
| 6 | 0.669 | 0.524 | air | asphere |
| 7 | -1.706 | 0.818 | 1.6125 / 24 | asphere |
| 8 | -0.762 | 0.545 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.26398 | 4.1118E-04 | 8.5137E-02 | 1.054E-03 | -3.1305E-01 | 5.3893E-01 | -2.5746E-01 | 1.588E-02 |
| 4 | 500 | 1.4575E-01 | 2.9778E-01 | -1.8603E+00 | 4.0358E+00 | -4.0708E+00 | 1.6431E+00 | -1.7845E-01 |
| 5 | -28.996 | -1.1315E+00 | 6.7305E+00 | -2.8827E+01 | -2.6092E+02 | 2.3782E+03 | -2.1616E+03 | -1.67E+04 |
| 6 | 2.1367 | 4.8124E+00 | -5.8232E+01 | 8.3806E+02 | -1.4158E+04 | 1.5056E+05 | -6.5218E+05 | 3.457E+05 |
| 7 | -125.98 | -3.5237E+00 | 3.8053E+01 | -2.8782E+02 | 1.0334E+03 | -1.1587E+03 | -1.7926E+03 | 4.0438E+03 |
| 8 | -0.76695 | -6.7446E-01 | 3.9725E+00 | -2.1423E+01 | 6.5252E+01 | -1.2469E+02 | 1.3327E+02 | -6.0733E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.025 | printed | Table 5 and 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the patent calls this an infrared lens for a single wavelength but does not name it.
  The table prints indices at the d line (1.636). The printed focal lengths of the single elements
  do not fit these: over all embodiments they give 1.6125 for 1.636. The indices fit plastics at
  about 0.94 um. The lens is written with these calculated indices; with them the printed focal
  length and image distance agree and the lens is sharper.
- The table was read by an AI from the text of the patent and traced before it was taken.
