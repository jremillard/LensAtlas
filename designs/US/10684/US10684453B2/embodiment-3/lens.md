# Infrared projection lens, 5 elements, 1.55 mm, f/2.6

- lens: US10684453B2/embodiment-3
- source: US10684453B2
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.55
- f_number: 2.6
- half_field_deg: 44.3
- wavelength_um: 0.94
- reading: AI

## Description

An infrared projection lens by Young Optics from the patent "Optical lens and projection device
having the same". It has 5 elements with 10 aspheric surfaces. The focal length is 1.55 mm at f/2.6,
with a half field of 44.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 0.94 um, calculated, see Notes. The Abbe number is the printed one, for the
  d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 0.94 um, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.128 | 0.263 | 1.64 / 19.46 | asphere |
| 2 | 3.022 | 0.063 | air | asphere |
| 3 | infinity | 0.272 | air | stop |
| 4 | -1.927 | 0.197 | 1.64 / 19.46 | asphere |
| 5 | 8.139 | 0.105 | air | asphere |
| 6 | -3.495 | 0.605 | 1.64 / 19.46 | asphere |
| 7 | -0.605 | 0.03 | air | asphere |
| 8 | 0.901 | 0.272 | 1.64 / 19.46 | asphere |
| 9 | 0.332 | 0.377 | air | asphere |
| 10 | 1.333 | 0.415 | 1.64 / 19.46 | asphere |
| 11 | 1.368 | 0.3 | air | asphere, diffractive |

Materials are index / Abbe number: the index at 0.94 um (calculated, see Notes) and the printed Abbe
number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.272 | 0 | 0 | 9.78E-02 | 0 | -2.27E+00 | 0 | 2.34E+01 | 0 | -1.71E+02 | 0 | 5.54E+02 | 0 | -7.42E+02 |
| 2 | -25.4 | 0 | 0 | -1.39E-01 | 0 | -2E+00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 20.5 | 0 | 0 | -1.08E+00 | 0 | -1.78E+00 | 0 | -9.02E+00 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 58.1 | 0 | 0 | -9.16E-01 | 0 | 2.71E-01 | 0 | -3.8E+00 | 0 | 1.04E+00 | 0 | 0 | 0 | 0 |
| 6 | -66.8 | 0 | 0 | -3.39E-01 | 0 | -1.85E+00 | 0 | 8.89E+00 | 0 | -3.77E+01 | 0 | 5E+01 | 0 | 6.63E+00 |
| 7 | -0.735 | 0 | 0 | 3.06E-01 | 0 | 1.21E-01 | 0 | -8.08E+00 | 0 | 3.27E+01 | 0 | -6E+01 | 0 | 4.16E+01 |
| 8 | -3.93 | 7.78E-02 | -1.48E-01 | -5E-01 | 2.77E-03 | 4.35E-01 | -1.4E-02 | 1.7E-01 | 9.84E-04 | -4.06E-01 | 4.68E-05 | 2.02E-01 | 1.15E-03 | -3.35E-02 |
| 9 | -2.24 | -2.68E-01 | 1.77E-01 | -4.04E-01 | -2.77E-02 | 3.44E-01 | -1.06E-02 | -3.09E-01 | -5.19E-03 | 1.95E-01 | -3.43E-04 | -7.04E-02 | 1.5E-03 | 1.09E-02 |
| 10 | -12.3 | 0 | 0 | 3.98E-02 | 0 | 2E-01 | 0 | -2.71E-01 | 0 | -1.11E-02 | 0 | 8.65E-02 | 0 | -2.2E-02 |
| 11 | -29.8 | 0 | 0 | -2.17E-01 | 0 | 2.54E-01 | 0 | -4.65E-02 | 0 | -1.64E-01 | 0 | 1.12E-01 | 0 | -2.07E-02 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 11 | -0.101 | 0.0304 | 0.00766 | -0.00399 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.55 | mm | 0.0465 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the drawings of the patent are for 930, 940 and 950 nm, but the table prints the index
  at the d line (1.67). At 940 nm this plastic has 1.640 (calculated: with it the printed focal
  length, the printed heights on the display for the printed field angles and a sharp picture come
  out together; the same plastic with the Abbe number 20.4 needs 1.634 near 940 nm in patents of
  other makers). The lens is written with this index.
- The printed image height of 2.851 mm is the full diagonal of the display.
- The real picture heights at seven printed field angles agree with the printed table 8 within about
  0.01 mm; at the outermost field angle (0.9 to 1.0 of the height) the sharpness suffers from the
  coefficients, which have three digits.
- Surface 11 is an asphere with a diffractive structure. The terms C1 to C4 of table 7 are those of
  r², r⁴, r⁶ and r⁸ and are called C2, C4, C6 and C8 here. The sign is proved: with it the printed
  picture heights come out within 0.004 mm up to 33 degrees (without the structure they are 0.02 mm
  too large) and the picture is sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
