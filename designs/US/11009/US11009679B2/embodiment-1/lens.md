# Infrared projection lens, 3 elements, 5.97 mm, f/2.6

- lens: US11009679B2/embodiment-1
- source: US11009679B2
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.97
- f_number: 2.6
- half_field_deg: 2.445
- wavelength_um: 0.94
- reading: AI

## Description

An infrared projection lens by Newmax Technology from the patent "Three-piece infrared single
wavelength projection lens system". It has 3 elements with 6 aspheric surfaces. The focal length is
5.97 mm at f/2.6, with a half field of 2.445 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 um, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 700 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.445 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 4.978 | 0.724 | 1.6237 / 21.5 | asphere |
| 3 | -1.619 | -0.224 | air | asphere |
| 4 | infinity | 0.25 | air | stop |
| 5 | 0.687 | 0.72 | 1.6237 / 21.5 | asphere |
| 6 | 0.193 | 1.012 | air | asphere |
| 7 | -0.334 | 0.532 | 1.6237 / 21.5 | asphere |
| 8 | -0.445 | 0.499 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -69.507 | 2.6183E-01 | -2.6153E-01 | 9.7126E-02 | -1.2788E-02 | 1.5759E-03 | 2.3038E-03 |
| 3 | -6.5824 | 9.3099E-02 | -1.9801E-01 | 1.0107E-01 | 5.6492E-02 | -8.1979E-02 | 2.9121E-02 |
| 5 | -0.49731 | -1.6216E-01 | -5.5685E-01 | -1.7392E+00 | 6.3501E+00 | -6.4523E+00 | 2.2633E+00 |
| 6 | -0.80491 | -4.8088E+00 | -8.4992E+00 | -1.4301E+02 | 2.1212E+03 | -1.3929E+04 | 3.7563E+04 |
| 7 | -0.5539 | 6.354E-01 | -5.018E+02 | 2.6285E+04 | -7.0107E+05 | 8.7304E+06 | -4.1319E+07 |
| 8 | -1.5357 | -3.1526E+00 | 4.7309E+01 | -7.5592E+02 | 6.0844E+03 | -2.4555E+04 | 3.9097E+04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.97 | mm | 0.0298 | printed | Table 1 and 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the patent calls this an infrared lens for a single wavelength but does not name it.
  The table prints indices at the d line (1.65). The printed focal lengths of the single elements do
  not fit these: over all embodiments they give 1.6237 for 1.65. The indices fit plastics at about
  0.94 um. The lens is written with these calculated indices; with them the printed focal length and
  image distance agree and the lens is sharper.
- The table was read by an AI from the text of the patent and traced before it was taken.
