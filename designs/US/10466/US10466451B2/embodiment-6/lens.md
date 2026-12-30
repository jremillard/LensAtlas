# Infrared projection lens, 2 elements, 3.3 mm, f/2.4

- lens: US10466451B2/embodiment-6
- source: US10466451B2
- example: Embodiment 6, in text.md
- type: projection lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.3
- f_number: 2.4
- half_field_deg: 7.65
- wavelength_um: 0.94
- reading: AI

## Description

An infrared projection lens by Newmax Technology from the patent "Two-piece infrared single
wavelength projection lens system". It has 2 elements with 4 aspheric surfaces. The focal length is
3.3 mm at f/2.4, with a half field of 7.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 um, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 340 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air |  |
| 2 | infinity | 0.05 | air | stop |
| 3 | 0.86 | 0.55 | 1.6112 / 24 | asphere |
| 4 | 1.79 | 1.11 | air | asphere |
| 5 | -0.51 | 1.03 | 1.6112 / 24 | asphere |
| 6 | -0.63 | 0.56 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -1.2107 | 1.9454E-01 | 6.0335E-01 | -3.1879E+00 | 1.1561E+01 | -1.9505E+01 | 1.4016E+01 |
| 4 | 0.88834 | 1.2563E-01 | 8.9542E-02 | -1.0412E+00 | 1.2755E+01 | -4.1414E+01 | 5.673E+01 |
| 5 | 0.11966 | 4.7092E-01 | -5.9872E+01 | 1.0862E+03 | -1.0821E+04 | 5.225E+04 | -9.626E+04 |
| 6 | -0.60821 | 4.212E-01 | -3.8951E+00 | 1.8267E+01 | -4.5358E+01 | 5.6576E+01 | -2.778E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.0165 | printed | Table 11 and 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the patent calls this an infrared lens for a single wavelength but does not name it.
  The table prints indices at the d line (1.636). The printed focal lengths of the single elements
  do not fit these: over all embodiments they give 1.6112 for 1.636. Glass of 1.694 / 53.2 has this
  index near 0.94 um. The lens is written with these calculated indices; with them the printed focal
  length and image distance agree and the lens is sharper.
- The table was read by an AI from the text of the patent and traced before it was taken.
