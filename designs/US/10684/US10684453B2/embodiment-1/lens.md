# Infrared projection lens, 5 elements, 1.54 mm, f/2.68

- lens: US10684453B2/embodiment-1
- source: US10684453B2
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.54
- f_number: 2.68
- half_field_deg: 44.1
- wavelength_um: 0.94
- reading: AI

## Description

An infrared projection lens by Young Optics from the patent "Optical lens and projection device
having the same". It has 5 elements with 10 aspheric surfaces. The focal length is 1.54 mm at
f/2.68, with a half field of 44.1 degrees.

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
- Half field: 44.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.996 | 0.314 | 1.6337 / 20.35 | asphere |
| 2 | 2.921 | 0.063 | air | asphere |
| 3 | infinity | 0.143 | air | stop |
| 4 | -0.968 | 0.347 | 1.6337 / 20.35 | asphere |
| 5 | -0.549 | 0.288 | air | asphere |
| 6 | -0.369 | 0.455 | 1.6337 / 20.35 | asphere |
| 7 | -0.341 | 0.03 | air | asphere |
| 8 | -10.798 | 0.408 | 1.6337 / 20.35 | asphere |
| 9 | -7.949 | 0.03 | air | asphere |
| 10 | 26.806 | 0.5 | 1.6337 / 20.35 | asphere |
| 11 | 0.332 | 0.331 | air | asphere |

Materials are index / Abbe number: the index at 0.94 um (calculated, see Notes) and the printed Abbe
number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.656 | 0 | 0 | -2.1E-02 | 0 | 2.36E+00 | 0 | -2.8E+01 | 0 | 1.72E+02 | 0 | -5.91E+02 | 0 | 7.34E+02 |
| 2 | -7.26 | 0 | 0 | -1.26E-01 | 0 | -7.1E+00 | 0 | 1.29E+02 | 0 | -1.64E+03 | 0 | 9.52E+03 | 0 | -2.02E+04 |
| 4 | -2.48 | 0 | 0 | -1.43E+00 | 0 | -6.91E+00 | 0 | 5.63E+01 | 0 | -2.1E+02 | 0 | 0 | 0 | 0 |
| 5 | -11.2 | 0 | 0 | -6.63E+00 | 0 | 5.7E+01 | 0 | -3.58E+02 | 0 | 1.32E+03 | 0 | -2.66E+03 | 0 | 2.61E+03 |
| 6 | -1.85 | 0 | 0 | -3.82E+00 | 0 | 6.16E+00 | 0 | 6.81E+01 | 0 | -4.36E+02 | 0 | 9.25E+02 | 0 | -6.5E+02 |
| 7 | -1.01 | 0 | 0 | 2.67E-01 | 0 | -1.11E+00 | 0 | -1.82E+00 | 0 | 2.27E+01 | 0 | -3.7E+01 | 0 | 1.71E+01 |
| 8 | 1.33 | -4.48E-01 | -3.59E-01 | 3.04E-01 | 9.41E-02 | 9.16E-02 | -3.65E-03 | 6.38E-03 | -1.69E-02 | -4.19E-02 | -1.54E-02 | -1.22E-03 | 4.25E-03 | 1.84E-02 |
| 9 | 34.3 | 0 | 0 | -6.99E-01 | 0 | 1.31E+00 | 0 | -2.44E+00 | 0 | 2.64E+00 | 0 | -1.51E+00 | 0 | 3.64E-01 |
| 10 | 80 | -1.38E-02 | 4.82E-02 | 3.17E-01 | -4.75E-03 | -4.13E-01 | -1.13E-03 | 1.8E-01 | -4.3E-04 | -2.37E-02 | -5.52E-05 | -1.71E-03 | 2.17E-05 | 4.21E-04 |
| 11 | -3.06 | -1.39E+00 | 1.33E+00 | -5.06E-01 | -8.54E-02 | 1.22E-01 | 2.84E-03 | -8.51E-02 | 9.41E-04 | 3.9E-02 | 2.85E-03 | -9.05E-03 | 1.84E-04 | 3.99E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.54 | mm | 0.0185 | printed | Table 1 |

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
