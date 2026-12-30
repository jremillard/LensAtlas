# Projection lens, 5 elements, 1 mm, f/2.2

- lens: US8508853B2/example-2
- source: US8508853B2
- example: Example 2, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.2
- half_field_deg: 28.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujifilm from the patent "Projection lens and projection-type display
apparatus". It has 5 elements with 4 aspheric surfaces. The focal length is 1 mm at f/2.2, with a
half field of 28.8 degrees.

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
- Half field: 28.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -60.973 | 0.166 | 1.491 / 57.6 | asphere |
| 2 | 0.951 | 1.231 | air | asphere |
| 3 | infinity | 0.842 | air | stop |
| 4 | -3.441 | 0.373 | 1.491 / 57.6 | asphere |
| 5 | -1.053 | 0.663 | air | asphere |
| 6 | 7.976 | 0.396 | 1.5891 / 61.1 |  |
| 7 | -1.636 | 0.006 | air |  |
| 8 | 2.076 | 0.41 | 1.5891 / 61.1 |  |
| 9 | -1.958 | 0.063 | 1.8052 / 25.4 |  |
| 10 | 2.302 | 0.628 | air |  |
| 11 | infinity | 1.366 | 1.5163 / 64.1 | plane plate |
| 12 | infinity | -0.0008029172 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -885.20352 | 2.90659E-02 | 1.91407E+00 | -2.76671E+00 | 8.99024E-01 | 8.40807E-01 | 4.22606E-01 | -3.12443E+00 | -7.6229E-02 | -8.65233E-01 | 1.18515E+01 | 1.91634E+01 | -4.97581E+01 | 8.26526E+00 | 9.65611E+00 |
| 2 | 0.77313 | 4.67163E-02 | 2.05579E+00 | -2.15195E+00 | -3.25343E-01 | 4.5337E+00 | -3.04617E+00 | 2.72758E+00 | 4.10609E+00 | -5.13537E+01 | -2.25821E+02 | -1.5536E+01 | 1.27374E+03 | 3.52733E+03 | -7.79478E+03 |
| 4 | 0 | 0 | 1.06453E-01 | -1.26085E+00 | 3.19168E+00 | -1.52412E+00 | -6.80541E+00 | 1.24574E+01 | -5.43317E+00 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 1.00878E-01 | 6.1516E-02 | -1.02472E+00 | 2.34889E+00 | 1.08831E+00 | -7.49129E+00 | 6.4516E+00 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
