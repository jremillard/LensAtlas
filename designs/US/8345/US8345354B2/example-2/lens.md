# Projection lens, 6 elements, 1 mm, f/1.4

- lens: US8345354B2/example-2
- source: US8345354B2
- example: Example 2, in text.md
- type: projection lens
- elements: 6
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
apparatus". It has 6 elements with 4 aspheric surfaces. The focal length is 1 mm at f/1.4.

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
| 1 | 2.274 | 0.15 | 1.491 / 57.6 | asphere |
| 2 | 0.614 | 1.5 | air | asphere |
| 3 | infinity | 0.33 | air | mask, stop |
| 4 | 1.936 | 0.29 | 1.7234 / 38.0 |  |
| 5 | -6.33 | 1.23 | air |  |
| 6 | -1.05 | 0.06 | 1.8052 / 25.4 |  |
| 7 | 2.981 | 0.03 | air |  |
| 8 | 4.935 | 0.46 | 1.5163 / 64.1 |  |
| 9 | -1.243 | 0.01 | air |  |
| 10 | 2.508 | 0.58 | 1.4875 / 70.2 |  |
| 11 | -1.737 | 0.01 | air |  |
| 12 | 1.975 | 0.28 | 1.491 / 57.6 | asphere |
| 13 | 9.421 | 0.54 | air | asphere |
| 14 | infinity | 1.54 | 1.5163 / 64.1 | plane plate |
| 15 | infinity | -0.002808742 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.595363E-01 | 1.183457E-01 | -9.719508E-01 | 1.893372E+00 | -2.629297E-02 | -3.333883E+00 | 3.531896E+00 | -1.238662E+00 | 2.639652E-02 | 1.532078E-02 | 7.675636E-03 | 3.523095E-03 |
| 2 | -1 | -1.572701E-01 | 6.579542E-02 | -8.918996E-02 | -5.09767E-01 | 1.880893E+00 | 1.635896E+00 | -7.544198E+00 | 5.305707E+00 | -2.289742E-01 | -1.281002E-01 | -6.528477E-02 | -3.131123E-02 |
| 12 | 0 | 0 | -5.778475E-02 | 3.942599E-02 | -5.965888E-02 | -6.449017E-03 | -3.035045E-02 | -9.497487E-04 | -4.429695E-02 | 0 | 0 | 0 | 0 |
| 13 | 0 | 0 | -2.99683E-02 | 7.613995E-02 | -7.921494E-02 | -1.174333E-02 | -5.130898E-02 | -3.289552E-03 | 1.115004E-03 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The spaces are printed with two decimals only, so the calculated focal length can differ by up to
  1 %.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
