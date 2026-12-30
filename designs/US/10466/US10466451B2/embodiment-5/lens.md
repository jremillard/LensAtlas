# Infrared projection lens, 2 elements, 3.33 mm, f/2.5

- lens: US10466451B2/embodiment-5
- source: US10466451B2
- example: Embodiment 5, in text.md
- type: projection lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.33
- f_number: 2.5
- half_field_deg: 7.5
- wavelength_um: 0.94
- reading: AI

## Description

An infrared projection lens by Newmax Technology from the patent "Two-piece infrared single
wavelength projection lens system". It has 2 elements with 4 aspheric surfaces. The focal length is
3.33 mm at f/2.5, with a half field of 7.5 degrees.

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
- Half field: 7.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air |  |
| 2 | infinity | 0.05 | air | stop |
| 3 | 0.979 | 1.107 | 1.6112 / 24 | asphere |
| 4 | 1.343 | 0.783 | air | asphere |
| 5 | -0.876 | 1.03 | 1.6112 / 24 | asphere |
| 6 | -0.813 | 0.63 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.82939 | 9.7377E-02 | 6.4112E-02 | -8.8674E-03 | 2.0174E-01 | -3.1401E-01 | 2.6378E-01 |
| 4 | 0.96178 | 1.6402E-01 | 1.6662E+00 | -1.5508E+01 | 1.1628E+02 | -4.0982E+02 | 6.3048E+02 |
| 5 | -0.5979 | -7.5849E-01 | -2.1847E+00 | 8.482E+00 | -8.2079E+01 | 2.667E+02 | -4.8349E+02 |
| 6 | -0.035047 | 6.6227E-02 | 3.1175E-01 | -1.3015E+00 | 5.0866E+00 | -8.8577E+00 | 6.9202E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0167 | printed | Table 9 and 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the patent calls this an infrared lens for a single wavelength but does not name it.
  The table prints indices at the d line (1.636). The printed focal lengths of the single elements
  do not fit these: over all embodiments they give 1.6112 for 1.636. Glass of 1.694 / 53.2 has this
  index near 0.94 um. The lens is written with these calculated indices; with them the printed focal
  length and image distance agree and the lens is sharper.
- The table was read by an AI from the text of the patent and traced before it was taken.
