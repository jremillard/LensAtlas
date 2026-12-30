# Infrared projection lens, 5 elements, 1.55 mm, f/2.5

- lens: US10684453B2/embodiment-2
- source: US10684453B2
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.55
- f_number: 2.5
- half_field_deg: 44.3
- wavelength_um: 0.94
- reading: AI

## Description

An infrared projection lens by Young Optics from the patent "Optical lens and projection device
having the same". It has 5 elements with 10 aspheric surfaces. The focal length is 1.55 mm at f/2.5,
with a half field of 44.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 0.94 um, calculated, see Notes. The Abbe number is the printed one, for the
  d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.926 | 0.303 | 1.6337 / 20.35 | asphere |
| 2 | 1.554 | 0.08 | air | asphere |
| 3 | infinity | 0.095 | air | stop |
| 4 | -1.525 | 0.361 | 1.6337 / 20.35 | asphere |
| 5 | -0.632 | 0.332 | air | asphere |
| 6 | -0.296 | 0.355 | 1.6337 / 20.35 | asphere |
| 7 | -0.401 | 0.05 | air | asphere |
| 8 | -6.473 | 0.54 | 1.6337 / 20.35 | asphere |
| 9 | -0.581 | 0.05 | air | asphere |
| 10 | -0.596 | 0.423 | 1.6337 / 20.35 | asphere |
| 11 | -11.895 | 0.3 | air | asphere |

Materials are index / Abbe number: the index at 0.94 um (calculated, see Notes) and the printed Abbe
number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.65 | 9.22E-01 | -6.33E-01 | -1.96E+01 | 2.03E+02 | -9.25E+02 | 1.45E+03 | 0 |
| 2 | -19 | 4.8E-01 | -4.93E+00 | 3.12E+01 | -6.76E+02 | 3.54E+03 | 0 | 0 |
| 4 | 19.6 | -7.22E-01 | 2.14E+00 | -3.95E+01 | 4.29E+02 | 0 | 0 | 0 |
| 5 | 0.256 | 2.06E-01 | 6.67E-01 | -2.17E+00 | 1.48E+01 | 0 | 0 | 0 |
| 6 | -0.897 | 2.98E+00 | -2.71E+00 | -5.49E+00 | 1.07E+01 | 0 | 0 | 0 |
| 7 | -0.776 | 7.65E-01 | 2.22E+00 | -3.22E+00 | -4.82E+00 | 1.11E+01 | 0 | 0 |
| 8 | 5.68 | -1.79E+00 | -2.45E+00 | 1.42E+01 | -1.84E+01 | 1.04E+01 | -2.29E+00 | 0 |
| 9 | -1.99 | -9.82E-01 | 3.75E+00 | -1.34E+01 | 2.37E+01 | -1.93E+01 | 6.02E+00 | 0 |
| 10 | -3 | 1.53E+00 | -2.64E+00 | 2.42E+00 | -1.06E+00 | -2.46E-04 | 1.57E-01 | -3.63E-02 |
| 11 | -99 | 9.6E-01 | -3.41E+00 | 5.35E+00 | -4.7E+00 | 2.37E+00 | -6.49E-01 | 7.57E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.55 | mm | 0.0186 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the drawings of the patent are for 930, 940 and 950 nm, but the table prints the index
  at the d line (1.66). At 940 nm this plastic has 1.6337 (calculated: with it the printed focal
  length, the printed heights on the display for the printed field angles and a sharp picture come
  out together; the same plastic with the Abbe number 20.4 needs 1.634 near 940 nm in patents of
  other makers). The lens is written with this index.
- The printed image height of 2.851 mm is the full diagonal of the display.
- The real picture heights at seven printed field angles agree with the printed table 8 within about
  0.01 mm; at the outermost field angle (0.9 to 1.0 of the height) the sharpness suffers from the
  coefficients, which have three digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
