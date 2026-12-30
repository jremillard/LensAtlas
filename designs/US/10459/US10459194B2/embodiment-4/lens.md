# Infrared projection lens, 4 elements, 4.5 mm, f/2.8

- lens: US10459194B2/embodiment-4
- source: US10459194B2
- example: Embodiment 4, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.5
- f_number: 2.8
- half_field_deg: 6.4
- wavelength_um: 0.94
- reading: AI

## Description

An infrared projection lens by Newmax Technology from the patent "Four-piece infrared single
wavelength projection lens system". It has 4 elements with 8 aspheric surfaces. The focal length is
4.5 mm at f/2.8, with a half field of 6.4 degrees.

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
- Half field: 6.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.188 | air |  |
| 2 | infinity | -0.188 | air | stop |
| 3 | 1.25 | 0.598 | 1.6809 / 53.2 | asphere |
| 4 | -2.107 | 0.031 | air | asphere |
| 5 | 2.738 | 0.33 | 1.6112 / 24.0 | asphere |
| 6 | 0.881 | 0.487 | air | asphere |
| 7 | -1.123 | 0.231 | 1.6112 / 24.0 | asphere |
| 8 | 0.575 | 0.52 | air | asphere |
| 9 | -5.86 | 0.64 | 1.6112 / 24.0 | asphere |
| 10 | -0.774 | 0.499 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.88505 | -3.1652E-02 | 2.8551E-03 | 4.3129E-02 | -1.8161E-01 | 0 | 0 |
| 4 | -42.96 | 1.9349E-01 | -4.6447E-02 | -2.3073E-01 | 3.1149E-02 | 0 | 0 |
| 5 | 11.819 | 3.9062E-01 | -3.3693E-01 | 2.1257E+00 | -3.8528E+00 | 3.706E+00 | 0 |
| 6 | -8.3987 | 9.4515E-02 | -1.0861E+00 | 8.0517E+00 | -1.1576E+01 | 2.3601E+00 | 0 |
| 7 | -3.5142 | -2.7674E+00 | 1.1256E+01 | 2.6507E+01 | -5.3141E+02 | 1.3214E+03 | 5.1795E+02 |
| 8 | -14.382 | 6.7752E+00 | -5.4368E+01 | 6.7506E+02 | -4.3912E+03 | 1.1235E+04 | -9.1903E+03 |
| 9 | 48.232 | 1.6746E-01 | -1.2985E+00 | 6.6627E+00 | -1.2881E+01 | 6.2733E+00 | 0 |
| 10 | -0.60709 | -2.1341E-01 | 1.5185E+00 | -8.3326E+00 | 1.7484E+01 | -1.4008E+01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.0225 | printed | Table 7 and 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the patent calls this an infrared lens for a single wavelength but does not name it.
  The table prints indices at the d line (1.694, 1.636). The printed focal lengths of the single
  elements do not fit these: over all embodiments they give 1.6809 for 1.694, 1.6112 for 1.636.
  Glass of 1.694 / 53.2 has this index near 0.94 um. The lens is written with these calculated
  indices; with them the printed focal length and image distance agree and the lens is sharper.
- In the aspheric table the rows E and F have two numbers for the four surfaces 3 to 6. They belong
  to surfaces 5 and 6: with them the lens is sharp, on surfaces 3 and 4 it is badly blurred.
- The table was read by an AI from the text of the patent and traced before it was taken.
