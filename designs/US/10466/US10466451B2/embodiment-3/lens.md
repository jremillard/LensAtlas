# Infrared projection lens, 2 elements, 3.34 mm, f/2.8

- lens: US10466451B2/embodiment-3
- source: US10466451B2
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.34
- f_number: 2.8
- half_field_deg: 7.5
- wavelength_um: 0.94
- reading: AI

## Description

An infrared projection lens by Newmax Technology from the patent "Two-piece infrared single
wavelength projection lens system". It has 2 elements with 4 aspheric surfaces. The focal length is
3.34 mm at f/2.8, with a half field of 7.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 um, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.02 | air |  |
| 2 | infinity | 0.02 | air | stop |
| 3 | 0.926 | 0.584 | 1.6112 / 24 | asphere |
| 4 | 1.701 | 1.2 | air | asphere |
| 5 | -0.819 | 1.098 | 1.6112 / 24 | asphere |
| 6 | -0.84 | 0.65 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.65438 | 6.1668E-02 | 5.9039E-01 | -2.4289E+00 | 7.7639E+00 | -1.1812E+01 | 7.5943E+00 |
| 4 | 4.1653 | -2.1286E-02 | 1.08E+00 | -6.3584E+00 | 2.8667E+01 | -6.2459E+01 | 5.6756E+01 |
| 5 | -1.2968 | -1.1934E+00 | 2.5743E+00 | -7.391E+01 | 5.6014E+02 | -1.751E+03 | 3.9483E+01 |
| 6 | 0.10929 | 6.5364E-02 | 2.0855E-01 | -1.1699E+00 | 8.6673E+00 | -2.1232E+01 | 1.867E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.34 | mm | 0.0167 | printed | Table 5 and 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the patent calls this an infrared lens for a single wavelength but does not name it.
  The table prints indices at the d line (1.636). The printed focal lengths of the single elements
  do not fit these: over all embodiments they give 1.6112 for 1.636. Glass of 1.694 / 53.2 has this
  index near 0.94 um. The lens is written with these calculated indices; with them the printed focal
  length and image distance agree and the lens is sharper.
- The table was read by an AI from the text of the patent and traced before it was taken.
