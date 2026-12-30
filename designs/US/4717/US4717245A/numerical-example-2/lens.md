# Camera lens, 11 elements, 100 mm, f/1

- lens: US4717245A/numerical-example-2
- source: US4717245A
- example: Numerical Example 2 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1
- half_field_deg: 22.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "High relative aperture Gauss type lens". It
has 11 elements and 2 aspheric surfaces. The focal length is 100 mm at f/1, with a half field of
22.6 degrees.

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
- Half field: 22.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 265.49 | 9.81 | 1.60311 / 60.7 | element 1 |
| 2 | 1254.83 | 0.19 | air |  |
| 3 | 168.21 | 9.42 | 1.6968 / 55.5 | element 2 |
| 4 | 522.76 | 0.29 | air |  |
| 5 | infinity | 7.69 | 1.51742 / 52.4 | element 3, asphere |
| 6 | 78.02 | 15 | 1.883 / 40.8 | element 4 |
| 7 | 280.28 | 2.5 | air |  |
| 8 | 1093.5 | 5.19 | 1.51742 / 52.4 | element 5 |
| 9 | 51.26 | 17.88 | air |  |
| 10 | infinity | 17.88 | air | stop |
| 11 | -48.88 | 3.86 | 1.84666 / 23.9 | element 6 |
| 12 | 148.01 | 25.5 | 1.883 / 40.8 | element 7 |
| 13 | -69.6 | 3.15 | air |  |
| 14 | -60.14 | 4.81 | 1.80518 / 25.4 | element 8 |
| 15 | infinity | 0.29 | air | asphere |
| 16 | -401.91 | 13.08 | 1.883 / 40.8 | element 9 |
| 17 | -99.27 | 0.19 | air |  |
| 18 | 3746.07 | 12.69 | 1.883 / 40.8 | element 10 |
| 19 | -139.62 | 0.96 | air |  |
| 20 | 142.39 | 8.85 | 1.55963 / 61.2 | element 11 |
| 21 | 961.53 | 74.4392 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 5 | 0 | 3.826E-03 | 6.521E-08 | 4.881E-11 | -1.684E-14 | 4.549E-18 |
| 15 | 0 | -3.846E-03 | 3.361E-08 | 8.434E-11 | -3.297E-14 | 5.35E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric surfaces are printed with an infinite radius; their curvature is in the first term,
  A, of power 2.
- The image distance is not printed; the last thickness is the paraxial focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
