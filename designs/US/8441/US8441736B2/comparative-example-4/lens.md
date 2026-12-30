# Projection lens, 5 elements, 1 mm, f/1.4

- lens: US8441736B2/comparative-example-4
- source: US8441736B2
- example: Comparative example 4, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujifilm from the patent "Lens for projection and projection-type display
apparatus". It has 5 elements with 4 aspheric surfaces. The focal length is 1 mm at f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.493 | 0.15 | 1.491 / 57.6 | asphere |
| 2 | 0.575 | 2.1 | air | asphere |
| 3 | infinity | 0.51 | air | mask, stop |
| 4 | 1.846 | 0.35 | 1.8 / 43.0 |  |
| 5 | -8.889 | 0.92 | air |  |
| 6 | -1.138 | 0.06 | 1.8052 / 25.4 |  |
| 7 | 1.827 | 0 | air |  |
| 8 | 1.714 | 0.36 | 1.713 / 53.9 |  |
| 9 | -1.158 | 0.01 | air |  |
| 10 | 15.59 | 0.3 | 1.491 / 57.6 | asphere |
| 11 | -1.949 | 0.51 | air | asphere |
| 12 | infinity | 1.54 | 1.5163 / 64.1 | plane plate |
| 13 | infinity | -0.004890121 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.2239E-01 | 5.2049E-02 | -9.7017E-01 | 2.0111E+00 | -5.5325E-02 | -3.3712E+00 | 3.5119E+00 | -1.2326E+00 | 2.968E-02 | 1.7219E-02 | 8.5358E-03 | 3.8754E-03 |
| 2 | -1 | -2.1338E-01 | -6.5894E-02 | 2.6213E-01 | -8.546E-01 | 1.9747E+00 | 1.8734E+00 | -7.4734E+00 | 5.2073E+00 | -3.2452E-01 | -1.9488E-01 | -1.0328E-01 | -5.0593E-02 |
| 10 | 0 | 0 | -4.4542E-01 | 8.1728E-02 | -5.6982E-01 | -2.679E-01 | -1.1405E-01 | -1.1762E-01 | -1.2791E-01 | 0 | 0 | 0 | 0 |
| 11 | 0 | 0 | -3.1779E-01 | 1.8907E-01 | -6.0108E-01 | -9.6248E-02 | 9.89E-02 | 9.8198E-02 | 7.0869E-02 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The spaces are printed with two decimals only, so the calculated focal length can differ by up to
  1 %.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
