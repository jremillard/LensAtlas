# Infrared projection lens, 2 elements, 3.4 mm, f/2.5

- lens: US10466451B2/embodiment-1
- source: US10466451B2
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.4
- f_number: 2.5
- half_field_deg: 7.4
- wavelength_um: 0.94
- reading: AI

## Description

An infrared projection lens by Newmax Technology from the patent "Two-piece infrared single
wavelength projection lens system". It has 2 elements with 4 aspheric surfaces. The focal length is
3.4 mm at f/2.5, with a half field of 7.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 um, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 0.913 | 0.541 | 1.6112 / 24 | asphere |
| 3 | 1.716 | 0.141 | air | asphere |
| 4 | infinity | 1.14 | air | stop |
| 5 | -0.546 | 0.936 | 1.6112 / 24 | asphere |
| 6 | -0.655 | 0.753 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.65186 | 7.4301E-02 | 6.8259E-01 | -3.6263E+00 | 1.2485E+01 | -2.0346E+01 | 1.3909E+01 |
| 3 | 6.5613 | -6.1619E-02 | 6.8336E-01 | -6.1357E+00 | 2.4993E+01 | -4.861E+01 | 2.7431E+01 |
| 5 | -0.72972 | -1.7043E+00 | 7.0489E+00 | -2.4166E+02 | 2.3632E+03 | -1.283E+04 | 2.5095E+04 |
| 6 | -0.40166 | 1.129E-02 | 5.6384E-01 | -3.718E+00 | 1.2776E+01 | -2.1204E+01 | 1.3946E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4 | mm | 0.017 | printed | Table 1 and 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the patent calls this an infrared lens for a single wavelength but does not name it.
  The table prints indices at the d line (1.636). The printed focal lengths of the single elements
  do not fit these: over all embodiments they give 1.6112 for 1.636. Glass of 1.694 / 53.2 has this
  index near 0.94 um. The lens is written with these calculated indices; with them the printed focal
  length and image distance agree and the lens is sharper.
- The table was read by an AI from the text of the patent and traced before it was taken.
