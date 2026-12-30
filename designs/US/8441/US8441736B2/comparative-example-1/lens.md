# Projection lens, 5 elements, 1 mm, f/1.4

- lens: US8441736B2/comparative-example-1
- source: US8441736B2
- example: Comparative example 1, in text.md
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
| 1 | 2.342 | 0.15 | 1.491 / 57.6 | asphere |
| 2 | 0.551 | 1.22 | air | asphere |
| 3 | 4.755 | 0.3 | 1.8 / 42.0 |  |
| 4 | -3.326 | 0.6 | air |  |
| 5 | infinity | 1.79 | air | mask, stop |
| 6 | -2.655 | 0.06 | 1.8052 / 25.4 |  |
| 7 | 2.431 | 0.03 | air |  |
| 8 | 3.284 | 0.44 | 1.7395 / 54.0 |  |
| 9 | -2.04 | 0.01 | air |  |
| 10 | 1.774 | 0.63 | 1.49 / 65.4 | asphere |
| 11 | -1.909 | 0.59 | air | asphere |
| 12 | infinity | 1.54 | 1.5163 / 64.1 | plane plate |
| 13 | infinity | -0.008503838 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.2226E-01 | -1.3203E-02 | -9.3862E-01 | 2.0421E+00 | -5.684E-02 | -3.3998E+00 | 3.5449E+00 | -1.2434E+00 | 2.9779E-02 | 1.5104E-02 | 6.5914E-03 | 6.4596E-03 |
| 2 | -1 | -2.113E-01 | -1.5646E-01 | -3.3501E-02 | -6.0628E-01 | 1.9923E+00 | 1.7944E+00 | -7.6092E+00 | 5.2388E+00 | -2.9865E-01 | -1.231E-01 | -4.48E-02 | -1.8071E-01 |
| 10 | 0 | 0 | -3.1744E-02 | -3.3533E-02 | 6.7395E-02 | -3.003E-02 | -3.3001E-02 | -1.2139E-03 | 8.3765E-03 | 0 | 0 | 0 | 0 |
| 11 | 0 | 0 | 1.7404E-02 | 7.2987E-02 | -9.4489E-02 | 5.5023E-03 | 3.2717E-02 | -2.3563E-03 | -2.1275E-02 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The spaces are printed with two decimals only, so the calculated focal length can differ by up to
  1 %.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
