# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4477154A/example-1
- source: US4477154A
- example: Example 1 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic objective". It has 5 elements
and 1 aspheric surface. The focal length is 100 mm at f/2.8, with a half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.75 | 8.51 | 1.6779 / 55.3 | element 1 |
| 2 | 101.73 | 2.72 | air |  |
| 3 | -117.24 | 2.9 | 1.84666 / 23.9 | element 2 |
| 4 | 80.06 | 4.4 | air |  |
| 5 | -84.22 | 3.71 | 1.5927 / 35.3 | element 3 |
| 6 | -54.55 | 0.53 | air |  |
| 7 | 78.83 | 5.14 | 1.5927 / 35.3 | element 4 |
| 8 | -157.09 | 22.13 | air |  |
| 9 | -19.05 | 3.48 | 1.49171 / 57.4 | element 5, asphere |
| 10 | -28.92 | 42.18723 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 9 | 0 | -2.99E-03 | -5.7E-05 | -3.65E-06 | 1.829E-06 | -1.597E-07 | -1.088E-08 | 2.147E-09 | -1.075E-10 | 1.752E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says "a stop is indicated at SR", in the drawing. Its place is not in the text;
  behind the fourth lens is a guess.
- Surface 9 uses odd and even powers; the printed sag differences at 0.7 and 0.5 of the radius
  (condition values) prove the coefficients.
- The table was read by an AI from the text of the patent and traced before it was taken.
