# Infrared projection lens, 4 elements, 4.5 mm, f/2.8

- lens: US10459194B2/embodiment-3
- source: US10459194B2
- example: Embodiment 3, in text.md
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
| 1 | infinity | 0.195 | air |  |
| 2 | infinity | -0.195 | air | stop |
| 3 | 1.24 | 0.6 | 1.6809 / 53.2 | asphere |
| 4 | -1.989 | 0.044 | air | asphere |
| 5 | 2.749 | 0.312 | 1.6112 / 24.0 | asphere |
| 6 | 0.842 | 0.473 | air | asphere |
| 7 | -1.101 | 0.223 | 1.6112 / 24.0 | asphere |
| 8 | 0.586 | 0.583 | air | asphere |
| 9 | -8.292 | 0.573 | 1.6112 / 24.0 | asphere |
| 10 | -0.804 | 0.501 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.79251 | -2.5483E-02 | 3.5504E-03 | 4.2414E-02 | -1.1998E-01 | 0 |
| 4 | -41.582 | 2.0448E-01 | 5.9631E-03 | -1.5132E-01 | -4.8274E-03 | 0 |
| 5 | 12.193 | 4.0801E-01 | -2.8E-01 | 2.1253E+00 | -3.8096E+00 | 3.9485E+00 |
| 6 | -8.4044 | 2.1216E-02 | -1.3395E+00 | 7.7099E+00 | -1.194E+01 | 1.1662E+00 |
| 7 | 0.82126 | -2.8399E+00 | 1.0214E+01 | 1.3405E+01 | -3.7861E+02 | 8.7233E+02 |
| 8 | -11.612 | 6.0132E+00 | -4.7873E+01 | 6.0287E+02 | -4.0165E+03 | 8.5908E+03 |
| 9 | 145.62 | 2.8051E-01 | -8.9883E-01 | 6.3373E+00 | -1.218E+01 | 6.7973E+00 |
| 10 | -0.78841 | -2.8899E-01 | 1.6858E+00 | -8.0383E+00 | 1.881E+01 | -1.5526E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.0225 | printed | Table 5 and 6 |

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
