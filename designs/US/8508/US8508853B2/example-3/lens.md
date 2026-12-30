# Projection lens, 5 elements, 1 mm, f/2.2

- lens: US8508853B2/example-3
- source: US8508853B2
- example: Example 3, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.2
- half_field_deg: 29.2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujifilm from the patent "Projection lens and projection-type display
apparatus". It has 5 elements with 4 aspheric surfaces. The focal length is 1 mm at f/2.2, with a
half field of 29.2 degrees.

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
- Half field: 29.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.949 | 0.158 | 1.491 / 57.6 | asphere |
| 2 | 0.396 | 1.659 | air | asphere |
| 3 | infinity | 0.42 | air | stop |
| 4 | 7.727 | 0.368 | 1.491 / 57.6 | asphere |
| 5 | -1.169 | 1.179 | air | asphere |
| 6 | 2.785 | 0.338 | 1.6 / 61.2 |  |
| 7 | -2.08 | 0.005 | air |  |
| 8 | -68.138 | 0.06 | 1.8 / 25.0 |  |
| 9 | 1.115 | 0.216 | air |  |
| 10 | 1.599 | 0.331 | 1.6 / 61.2 |  |
| 11 | -4.12 | 0.47 | air |  |
| 12 | infinity | 1.365 | 1.5163 / 64.1 | plane plate |
| 13 | infinity | 0.0004637163 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.3635 | -5.16983E-02 | -9.41955E-01 | -4.213E-01 | 3.45957E+00 | 1.98249E-01 | -2.52801E+00 | -5.3366E+00 | 4.54411E-01 | 1.56875E+00 | 1.36346E+01 | 1.8987E+01 | -4.90097E+01 | 1.49209E+01 | 5.05267E-01 |
| 2 | -0.7498 | -1.41224E-01 | -7.02553E-01 | -2.00332E+00 | 2.69913E+00 | 7.99458E+00 | 8.26035E-01 | -4.63836E+00 | -2.34827E+01 | -6.85232E+01 | -1.5887E+02 | 1.13066E+02 | 1.02263E+03 | 2.31757E+03 | -5.41619E+03 |
| 4 | 0 | 0 | 1.40508E-01 | -1.10938E+00 | 3.98354E+00 | -3.41692E+00 | -7.57438E+00 | 1.86016E+01 | -9.81159E+00 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 1.51961E-01 | 4.67E-02 | -9.53845E-01 | 3.37556E+00 | 2.13635E-01 | -1.13349E+01 | 1.23288E+01 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
