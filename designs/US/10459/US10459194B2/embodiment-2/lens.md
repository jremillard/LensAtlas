# Infrared projection lens, 4 elements, 4.49 mm, f/2.8

- lens: US10459194B2/embodiment-2
- source: US10459194B2
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.49
- f_number: 2.8
- half_field_deg: 6.4
- wavelength_um: 0.94
- reading: AI

## Description

An infrared projection lens by Newmax Technology from the patent "Four-piece infrared single
wavelength projection lens system". It has 4 elements with 8 aspheric surfaces. The focal length is
4.49 mm at f/2.8, with a half field of 6.4 degrees.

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
| 1 | infinity | 0.386 | air |  |
| 2 | infinity | -0.386 | air | stop |
| 3 | 0.967 | 0.628 | 1.6809 / 53.2 | asphere |
| 4 | -11.955 | 0.05 | air | asphere |
| 5 | 2.521 | 0.307 | 1.6112 / 24.0 | asphere |
| 6 | 0.84 | 0.433 | air | asphere |
| 7 | -0.958 | 0.209 | 1.6112 / 24.0 | asphere |
| 8 | 0.798 | 0.613 | air | asphere |
| 9 | -24.441 | 0.561 | 1.6112 / 24.0 | asphere |
| 10 | -0.867 | 0.509 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.47373 | 5.8676E-03 | 1.5655E-01 | 5.8754E-02 | 9.8624E-02 | 0 | 0 |
| 4 | -500 | 4.8166E-01 | 1.3966E+00 | 1.9361E-01 | -3.5861E+00 | 0 | 0 |
| 5 | 11.269 | 4.5659E-01 | 2.8239E+00 | 1.2858E-01 | -6.7087E+00 | -3.8747E+00 | 4.6024E+01 |
| 6 | -5.472 | 6.1166E-01 | 2.3037E+00 | -4.2978E+00 | 3.7456E+01 | 2.2735E+02 | -6.9418E+02 |
| 7 | 3.5847 | -2.079E+00 | 1.2453E+01 | -7.0046E+01 | 8.4522E+02 | -6.9062E+03 | 1.3841E+04 |
| 8 | -2.3102 | -1.1886E-01 | 1.0168E+01 | 3.7721E+01 | -7.668E+01 | -5.3374E+03 | 1.9116E+04 |
| 9 | 136.24 | 1.7513E-02 | -7.6911E-01 | 4.3536E+00 | -6.9622E+00 | 8.1794E+00 | -7.2187E+00 |
| 10 | -0.77606 | -3.3955E-01 | 1.3941E+00 | -6.4229E+00 | 1.5429E+01 | -1.7176E+01 | 8.929E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.49 | mm | 0.0225 | printed | Table 3 and 4 |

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
