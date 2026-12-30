# Projection lens, 7 elements, 1 mm, f/1.4

- lens: US8462438B2/example-3
- source: US8462438B2
- example: Example 3, in text.md
- type: projection lens
- elements: 7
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
apparatus". It has 7 elements with 4 aspheric surfaces. The focal length is 1 mm at f/1.4.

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
| 1 | 2.328 | 0.15 | 1.491 / 57.6 | asphere |
| 2 | 0.99 | 0.38 | air | asphere |
| 3 | 6.268 | 0.09 | 1.5163 / 64.1 |  |
| 4 | 1.27 | 0.97 | air |  |
| 5 | infinity | 0.43 | air | mask, stop |
| 6 | 1.779 | 0.31 | 1.7234 / 38.0 |  |
| 7 | -5.976 | 1.09 | air |  |
| 8 | -1.004 | 0.06 | 1.8052 / 25.4 |  |
| 9 | 3.259 | 0.03 | air |  |
| 10 | 5.246 | 0.49 | 1.5163 / 64.1 |  |
| 11 | -1.165 | 0.01 | air |  |
| 12 | 2.283 | 0.61 | 1.4875 / 70.2 |  |
| 13 | -1.836 | 0.01 | air |  |
| 14 | 1.842 | 0.3 | 1.491 / 57.6 | asphere |
| 15 | 4.428 | 0.55 | air | asphere |
| 16 | infinity | 1.54 | 1.5163 / 64.1 | plane plate |
| 17 | infinity | -0.02225213 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.4862E-02 | 2.0649E-01 | -1.1356E+00 | 1.9398E+00 | -1.2102E-03 | -3.37E+00 | 3.5593E+00 | -1.247E+00 | 3.1014E-02 | 1.8307E-02 | 9.221E-03 | 4.2289E-03 |
| 2 | -1 | 8.4845E-02 | 8.5136E-03 | 8.9855E-02 | -6.3936E-01 | 1.725E+00 | 1.6754E+00 | -7.4841E+00 | 5.4348E+00 | -2.0479E-01 | -1.254E-01 | -6.8187E-02 | -3.4292E-02 |
| 14 | 0 | 0 | -6.135E-02 | 2.4184E-02 | -9.3703E-02 | -2.6689E-02 | -2.6979E-02 | 7.4923E-03 | -4.1024E-02 | 0 | 0 | 0 | 0 |
| 15 | 0 | 0 | -1.9972E-02 | 4.6385E-02 | -1.1976E-01 | -2.6628E-02 | -4.3726E-02 | 9.8482E-03 | 1.1396E-02 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The spaces are printed with two decimals only, so the calculated focal length can differ by up to
  1 %.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
