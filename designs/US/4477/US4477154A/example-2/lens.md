# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4477154A/example-2
- source: US4477154A
- example: Example 2 in text.md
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
| 1 | 26.47 | 8.45 | 1.62041 / 60.3 | element 1 |
| 2 | 109.35 | 2.6 | air |  |
| 3 | -96.57 | 2.32 | 1.84666 / 23.9 | element 2 |
| 4 | 94.32 | 4.41 | air |  |
| 5 | -71.61 | 3.52 | 1.64769 / 33.8 | element 3 |
| 6 | -52.77 | 0.42 | air |  |
| 7 | 84.6 | 5.23 | 1.5927 / 35.3 | element 4 |
| 8 | -105.52 | 20.25 | air |  |
| 9 | -18.18 | 3.48 | 1.49171 / 57.4 | element 5, asphere |
| 10 | -30.98 | 42.29572 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 9 | 0 | -3.591E-03 | -9.735E-05 | 7.874E-07 | 1.701E-06 | -1.641E-07 | -1.09E-08 | 2.15E-09 | -1.074E-10 | 1.746E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says "a stop is indicated at SR", in the drawing. Its place is not in the text;
  behind the fourth lens is a guess.
- Surface 9 uses odd and even powers; the printed sag differences at 0.7 and 0.5 of the radius
  (condition values) prove the coefficients.
- The table was read by an AI from the text of the patent and traced before it was taken.
