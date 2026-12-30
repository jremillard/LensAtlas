# Projection lens, 7 elements, 1 mm, f/1.5

- lens: US8462438B2/example-2
- source: US8462438B2
- example: Example 2, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujifilm from the patent "Lens for projection and projection-type display
apparatus". It has 7 elements with 6 aspheric surfaces. The focal length is 1 mm at f/1.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.456 | 0.15 | 1.491 / 57.6 | asphere |
| 2 | 0.584 | 0.39 | air | asphere |
| 3 | 0.843 | 0.13 | 1.491 / 57.6 | asphere |
| 4 | 0.671 | 0.81 | air | asphere |
| 5 | infinity | 0.66 | air | mask, stop |
| 6 | 1.92 | 0.33 | 1.7015 / 41.2 |  |
| 7 | -4.122 | 1.12 | air |  |
| 8 | -1.009 | 0.06 | 1.8052 / 25.4 |  |
| 9 | 3.259 | 0.04 | air |  |
| 10 | 8.342 | 0.4 | 1.5163 / 64.1 |  |
| 11 | -1.07 | 0.01 | air |  |
| 12 | 2.282 | 0.56 | 1.4875 / 70.2 |  |
| 13 | -1.87 | 0.01 | air |  |
| 14 | 1.8 | 0.25 | 1.491 / 57.6 | asphere |
| 15 | 3.67 | 0.54 | air | asphere |
| 16 | infinity | 1.54 | 1.5163 / 64.1 | plane plate |
| 17 | infinity | -0.001249907 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.4087E-01 | 5.7523E-01 | -1.4615E+00 | 1.854E+00 | 5.6049E-02 | -3.2092E+00 | 3.6697E+00 | -1.2993E+00 |
| 2 | -1 | -1.5315E-01 | -4.3375E-01 | 1.9835E+00 | -3.3526E+00 | 1.117E+00 | 3.4662E+00 | -5.7637E+00 | 3.4975E+00 |
| 3 | 0 | 0 | -2.2059E+00 | 1.3574E-01 | 1.2002E+00 | 1.0753E+00 | 1.2712E-01 | -9.2291E-01 | -1.2333E+00 |
| 4 | -1 | 0 | -2.1855E+00 | 9.7954E-01 | 1.3798E+00 | 1.0836E+00 | -3.4419E-02 | -1.4543E+00 | -3.9121E-01 |
| 14 | 0 | 0 | -9.9651E-02 | 0 | -1.5628E-01 | 0 | 9.4794E-03 | 0 | 5.2511E-02 |
| 15 | 0 | 0 | -8.0922E-02 | 0 | -2.0374E-01 | 0 | 1.3115E-01 | 0 | 5.3633E-03 |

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
