# Projection lens, 7 elements, 1 mm, f/1.5

- lens: US8462438B2/example-6
- source: US8462438B2
- example: Example 6, in text.md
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
apparatus". It has 7 elements with 4 aspheric surfaces. The focal length is 1 mm at f/1.5.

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
| 1 | 2.121 | 0.09 | 1.5163 / 64.1 |  |
| 2 | 0.94 | 0.3 | air |  |
| 3 | 2.313 | 0.13 | 1.491 / 57.6 | asphere |
| 4 | 0.944 | 1.22 | air | asphere |
| 5 | infinity | 0.09 | air | mask, stop |
| 6 | 1.651 | 0.25 | 1.7234 / 38.0 |  |
| 7 | -11.73 | 1.28 | air |  |
| 8 | -0.927 | 0.05 | 1.7847 / 25.7 |  |
| 9 | 3.208 | 0.02 | air |  |
| 10 | 4.381 | 0.45 | 1.5163 / 64.1 |  |
| 11 | -1.163 | 0.01 | air |  |
| 12 | 3.25 | 0.46 | 1.5163 / 64.1 |  |
| 13 | -1.872 | 0.01 | air |  |
| 14 | 1.967 | 0.42 | 1.491 / 57.6 | asphere |
| 15 | -29.83 | 0.56 | air | asphere |
| 16 | infinity | 1.54 | 1.5163 / 64.4 | plane plate |
| 17 | infinity | -0.009842326 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -7.4248E-02 | 3.7814E-01 | -8.3593E-01 | 1.0884E+00 | -9.7686E-02 | -8.3277E-01 | -5.004E-01 | 6.0759E-01 | 1.3235E+00 | 3.6375E-01 | -1.801E+00 | 1.9811E-01 |
| 4 | 0 | -4.4189E-02 | -8.2934E-02 | 4.7448E-01 | -1.1938E+00 | 2.9354E-01 | 1.046E+00 | 2.0304E-01 | -1.7565E+00 | -2.3074E+00 | 1.9797E+00 | 8.5076E+00 | -8.9165E+00 |
| 14 | 0 | 0 | 5.3354E-03 | -9.7769E-02 | 8.7823E-02 | -4.184E-03 | -4.1648E-02 | -2.4721E-02 | 5.3141E-02 | 0 | 0 | 0 | 0 |
| 15 | 0 | 0 | 3.1353E-02 | -5.5499E-02 | -9.9458E-03 | 7.9058E-02 | -4.7854E-02 | -2.7337E-02 | 4.9334E-02 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The spaces are printed with two decimals only, so the calculated focal length can differ by up to
  1 %.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
