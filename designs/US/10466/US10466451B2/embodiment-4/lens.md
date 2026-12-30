# Infrared projection lens, 2 elements, 3.32 mm, f/2.5

- lens: US10466451B2/embodiment-4
- source: US10466451B2
- example: Embodiment 4, in text.md
- type: projection lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.32
- f_number: 2.5
- half_field_deg: 7.55
- wavelength_um: 0.94
- reading: AI

## Description

An infrared projection lens by Newmax Technology from the patent "Two-piece infrared single
wavelength projection lens system". It has 2 elements with 4 aspheric surfaces. The focal length is
3.32 mm at f/2.5, with a half field of 7.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 um, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | infinity | 0 | air | stop |
| 3 | 0.908 | 0.561 | 1.6112 / 24 | asphere |
| 4 | 1.979 | 1.079 | air | asphere |
| 5 | -0.666 | 1.194 | 1.6112 / 24 | asphere |
| 6 | -0.778 | 0.597 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.71315 | 5.875E-02 | 6.5049E-01 | -3.0077E+00 | 9.3928E+00 | -1.4254E+01 | 9.2385E+00 |
| 4 | 8.0198 | -1.3233E-01 | 1.2051E+00 | -7.9434E+00 | 2.64E+01 | -4.4061E+01 | 2.5239E+01 |
| 5 | -0.62421 | -1.2955E+00 | 5.043E+00 | -1.0768E+02 | 5.5955E+02 | -7.7847E+02 | -2.0247E+03 |
| 6 | -0.075226 | 1.6632E-01 | 1.6926E-01 | -1.2066E+00 | 6.6949E+00 | -1.2866E+01 | 1.0428E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.32 | mm | 0.0166 | printed | Table 7 and 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the patent calls this an infrared lens for a single wavelength but does not name it.
  The table prints indices at the d line (1.636). The printed focal lengths of the single elements
  do not fit these: over all embodiments they give 1.6112 for 1.636. Glass of 1.694 / 53.2 has this
  index near 0.94 um. The lens is written with these calculated indices; with them the printed focal
  length and image distance agree and the lens is sharper.
- The table was read by an AI from the text of the patent and traced before it was taken.
