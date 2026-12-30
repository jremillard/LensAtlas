# Infrared projection lens, 3 elements, 4.45 mm, f/2.87

- lens: US11635599B2/embodiment-3
- source: US11635599B2
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.45
- f_number: 2.87
- half_field_deg: 6.15
- wavelength_um: 0.94
- reading: AI

## Description

An infrared projection lens by Newmax Technology from the patent "Three-piece infrared single
wavelength projection lens system". It has 3 elements with 6 aspheric surfaces. The focal length is
4.45 mm at f/2.87, with a half field of 6.15 degrees.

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
- Half field: 6.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.43 | air |  |
| 2 | infinity | -0.43 | air | stop |
| 3 | 0.898 | 0.749 | 1.62 / 22.5 | asphere |
| 4 | 2.339 | 0.656 | air | asphere |
| 5 | 2.721 | 0.229 | 1.62 / 22.5 | asphere |
| 6 | 0.398 | 0.646 | air | asphere |
| 7 | -2.032 | 0.541 | 1.62 / 22.5 | asphere |
| 8 | -0.701 | 0.5 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.5174 | 2.7283E-03 | 6.438E-01 | -8.4914E-01 | -5.3409E+00 | 2.6592E+01 | -4.2849E+01 | 2.5037E+01 |
| 4 | -142.59 | 1.0475E+00 | -2.4361E+00 | -3.5446E+00 | 3.9642E+01 | 5.5589E+01 | -6.716E+02 | 1.0868E+03 |
| 5 | -100.02 | -1.4478E+00 | -2.4562E+00 | 1.7514E+01 | -9.3176E+01 | 1.5596E+03 | -1.33E+04 | 3.0163E+04 |
| 6 | -0.30743 | -1.3844E+00 | -2.1504E+01 | 2.2E+02 | 2.1477E+03 | -3.0214E+04 | -7.13E+04 | 1.2891E+06 |
| 7 | 11.212 | -1.9589E-02 | 2.2048E+00 | -4.948E+01 | 4.3833E+02 | -1.9532E+03 | 4.2907E+03 | -3.4209E+03 |
| 8 | -0.36286 | -8.8048E-02 | 3.9362E-01 | -6.3256E+00 | 2.3498E+01 | -2.5256E+01 | -5.9182E+01 | 1.1248E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.45 | mm | 0.0223 | printed | Table 5 and 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the patent calls this an infrared lens for a single wavelength but does not name it.
  The table prints indices at the d line (1.64). The printed focal lengths of the single elements do
  not fit these: over all embodiments they give 1.6200 for 1.64. The indices fit plastics at about
  0.94 um. The lens is written with these calculated indices; with them the printed focal length and
  image distance agree and the lens is sharper.
- The table was read by an AI from the text of the patent and traced before it was taken.
