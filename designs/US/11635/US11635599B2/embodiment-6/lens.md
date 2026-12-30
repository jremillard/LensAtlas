# Infrared projection lens, 3 elements, 3.97 mm, f/2.82

- lens: US11635599B2/embodiment-6
- source: US11635599B2
- example: Embodiment 6, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.97
- f_number: 2.82
- half_field_deg: 7.85
- wavelength_um: 0.94
- reading: AI

## Description

An infrared projection lens by Newmax Technology from the patent "Three-piece infrared single
wavelength projection lens system". It has 3 elements with 6 aspheric surfaces. The focal length is
3.97 mm at f/2.82, with a half field of 7.85 degrees.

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
- Half field: 7.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.293 | air |  |
| 2 | infinity | -0.293 | air | stop |
| 3 | 0.926 | 1.069 | 1.62 / 22.5 | asphere |
| 4 | 1.251 | 0.051 | air | asphere |
| 5 | 0.71 | 0.352 | 1.62 / 22.5 | asphere |
| 6 | 0.328 | 0.92 | air | asphere |
| 7 | -3.183 | 0.499 | 1.62 / 22.5 | asphere |
| 8 | -0.846 | 0.497 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.56401 | -1.6428E-02 | 8.1745E-01 | -1.3449E+00 | -4.9451E+00 | 2.6908E+01 | -4.4007E+01 | 2.513E+01 |
| 4 | -43.578 | -2.6361E-01 | -2.9659E+00 | -5.8955E-01 | 3.5679E+01 | 3.2559E+00 | -6.8803E+02 | 1.7467E+03 |
| 5 | -6.5526 | -2.272E+00 | -5.64E+00 | 2.742E+00 | 1.3062E+02 | 1.2816E+02 | -3.3157E+03 | 8.1795E+03 |
| 6 | -0.3082 | -5.6866E+00 | 1.368E+01 | -3.4458E+02 | 3.3672E+03 | -5.3217E+03 | -1.4323E+05 | 6.6102E+05 |
| 7 | 19.174 | -6.1405E-01 | 3.1173E+00 | -5.6228E+01 | 4.4004E+02 | -1.9466E+03 | 4.4551E+03 | -3.9231E+03 |
| 8 | -0.30185 | -4.1953E-01 | 1.2036E+00 | -8.6245E+00 | 2.3537E+01 | -1.7879E+01 | -5.4213E+01 | 9.0815E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.97 | mm | 0.0199 | printed | Table 11 and 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the patent calls this an infrared lens for a single wavelength but does not name it.
  The table prints indices at the d line (1.64). The printed focal lengths of the single elements do
  not fit these: over all embodiments they give 1.6200 for 1.64. The indices fit plastics at about
  0.94 um. The lens is written with these calculated indices; with them the printed focal length and
  image distance agree and the lens is sharper.
- The table was read by an AI from the text of the patent and traced before it was taken.
