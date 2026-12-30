# Projection lens, 5 elements, 1 mm, f/1.4

- lens: US8441736B2/comparative-example-2
- source: US8441736B2
- example: Comparative example 2, in text.md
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
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.937 | 0.15 | 1.491 / 57.6 | asphere |
| 2 | 0.667 | 1.47 | air | asphere |
| 3 | 1.377 | 0.35 | 1.5969 / 38.7 |  |
| 4 | -13.567 | 0.28 | air |  |
| 5 | infinity | 1.02 | air | mask, stop |
| 6 | -0.639 | 0.06 | 1.8052 / 25.4 |  |
| 7 | 8.543 | 0 | air |  |
| 8 | 7.859 | 0.48 | 1.49 / 65.4 |  |
| 9 | -0.799 | 0.01 | air |  |
| 10 | 1.791 | 0.62 | 1.65 / 59.0 | asphere |
| 11 | -1.504 | 0.46 | air | asphere |
| 12 | infinity | 1.54 | 1.5163 / 64.1 | plane plate |
| 13 | infinity | -0.009360926 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.8674E-01 | -1.1005E-02 | -9.3307E-01 | 2.0649E+00 | -5.9625E-02 | -3.4499E+00 | 3.5957E+00 | -1.2669E+00 | 3.1473E-02 | 1.8677E-02 | 9.4389E-03 | 4.3585E-03 |
| 2 | -1 | -1.9549E-01 | -7.0102E-02 | -1.878E-02 | -6.0384E-01 | 2.0242E+00 | 1.8414E+00 | -7.6922E+00 | 5.3512E+00 | -3.2493E-01 | -1.928E-01 | -1.017E-01 | -4.9804E-02 |
| 10 | 0 | 0 | -9.1455E-02 | -1.3967E-02 | 7.4936E-02 | -3.5507E-02 | -3.7974E-02 | 1.8274E-03 | 1.7676E-02 | 0 | 0 | 0 | 0 |
| 11 | 0 | 0 | 4.35E-02 | 6.8161E-02 | -9.5489E-02 | 1.0365E-02 | 3.7089E-02 | 1.7592E-03 | -1.3582E-02 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The spaces are printed with two decimals only, so the calculated focal length can differ by up to
  1 %.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
