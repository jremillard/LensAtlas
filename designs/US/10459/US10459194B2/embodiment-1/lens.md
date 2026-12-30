# Infrared projection lens, 4 elements, 4.8 mm, f/2.8

- lens: US10459194B2/embodiment-1
- source: US10459194B2
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.8
- f_number: 2.8
- half_field_deg: 6
- wavelength_um: 0.94
- reading: AI

## Description

An infrared projection lens by Newmax Technology from the patent "Four-piece infrared single
wavelength projection lens system". It has 4 elements with 8 aspheric surfaces. The focal length is
4.8 mm at f/2.8, with a half field of 6 degrees.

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
- Half field: 6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.226 | air |  |
| 2 | infinity | -0.226 | air | stop |
| 3 | 1.314 | 0.598 | 1.6809 / 53.2 | asphere |
| 4 | -97.791 | 0.036 | air | asphere |
| 5 | 4.263 | 0.327 | 1.6112 / 24.0 | asphere |
| 6 | 4.808 | 0.608 | air | asphere |
| 7 | -2.03 | 0.25 | 1.6112 / 24.0 | asphere |
| 8 | 0.568 | 0.779 | air | asphere |
| 9 | -5.179 | 0.513 | 1.6112 / 24.0 | asphere |
| 10 | -0.917 | 0.398 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.84403 | -1.0677E-02 | -1.8032E-02 | -7.6615E-02 | 1.3092E-02 | 0 | 0 |
| 4 | -326.22 | 2.601E-02 | -1.4891E-02 | 1.9209E-02 | -1.5576E-02 | 0 | 0 |
| 5 | 16.912 | 4.7586E-02 | 9.4453E-02 | 6.0812E-02 | 1.1717E-02 | 2.2304E-03 | -1.302E-01 |
| 6 | -73.427 | -4.711E-02 | -9.2715E-02 | 5.9737E-02 | 3.4487E-02 | -4.0669E-02 | -6.1812E-02 |
| 7 | 19.126 | -6.7094E-01 | 2.2042E+00 | 1.102E+00 | -4.6783E+01 | 3.5677E+02 | -1.443E+02 |
| 8 | -3.0145 | 1.5973E+00 | 8.3575E+00 | -8.4614E+01 | 2.2472E+02 | 4.597E+03 | -2.7594E+04 |
| 9 | 55.651 | 7.9115E-02 | -1.0659E+00 | 4.2545E+00 | -4.5758E+00 | 2.2936E+00 | 1.6728E+00 |
| 10 | -0.86108 | -3.2845E-01 | 5.6358E-01 | -2.1332E+00 | 2.8358E+00 | 7.7635E-01 | -1.7925E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.8 | mm | 0.024 | printed | Table 1 and 2 |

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
