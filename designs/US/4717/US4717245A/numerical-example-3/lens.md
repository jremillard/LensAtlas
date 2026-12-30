# Camera lens, 11 elements, 100 mm, f/1

- lens: US4717245A/numerical-example-3
- source: US4717245A
- example: Numerical Example 3 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1
- half_field_deg: 22.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "High relative aperture Gauss type lens". It
has 11 elements and 2 aspheric surfaces. The focal length is 100 mm at f/1, with a half field of
22.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 202.86 | 12.38 | 1.60311 / 60.7 | element 1 |
| 2 | 777.09 | 0.19 | air |  |
| 3 | 167.94 | 12.38 | 1.60311 / 60.7 | element 2 |
| 4 | 513.29 | 0.19 | air |  |
| 5 | infinity | 5.8 | 1.49831 / 65 | element 3, asphere |
| 6 | 60.33 | 16.83 | 1.7725 / 49.6 | element 4 |
| 7 | 223.73 | 1.93 | air |  |
| 8 | 345.74 | 5.61 | 1.53172 / 48.9 | element 5 |
| 9 | 46.63 | 26.11 | air |  |
| 10 | infinity | 18.96 | air | stop |
| 11 | -44.54 | 4.84 | 1.84666 / 23.9 | element 6 |
| 12 | 513.02 | 21.28 | 1.883 / 40.8 | element 7 |
| 13 | -59.36 | 4.84 | 1.68893 / 31.1 | element 8 |
| 14 | infinity | 0.29 | air | asphere |
| 15 | -767.37 | 12.57 | 1.804 / 46.6 | element 9 |
| 16 | -111.18 | 0.29 | air |  |
| 17 | 2131.69 | 14.89 | 1.7725 / 49.6 | element 10 |
| 18 | -112.98 | 0.97 | air |  |
| 19 | 134.61 | 8.41 | 1.60311 / 60.7 | element 11 |
| 20 | 967.11 | 74.67178 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 5 | 0 | 3.611E-03 | 4.878E-08 | 3.087E-12 | 2.204E-15 |
| 14 | 0 | -2.901E-03 | 1.892E-07 | 3.507E-11 | -3.178E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric surfaces are printed with an infinite radius; their curvature is in the first term,
  A, of power 2.
- The image distance is not printed; the last thickness is the paraxial focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
