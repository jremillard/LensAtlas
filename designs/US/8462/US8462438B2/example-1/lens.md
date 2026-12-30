# Projection lens, 7 elements, 1 mm, f/1.6

- lens: US8462438B2/example-1
- source: US8462438B2
- example: Example 1, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujifilm from the patent "Lens for projection and projection-type display
apparatus". It has 7 elements with 4 aspheric surfaces. The focal length is 1 mm at f/1.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.991 | 0.14 | 1.491 / 57.6 | asphere |
| 2 | 1.085 | 0.39 | air | asphere |
| 3 | -12.536 | 0.09 | 1.491 / 57.6 | asphere |
| 4 | 4.375 | 1.05 | air | asphere |
| 5 | 4.059 | 0.25 | 1.7432 / 49.3 |  |
| 6 | -2.724 | 1.7 | air |  |
| 7 | infinity | 0.33 | air | mask, stop |
| 8 | -2.441 | 0.06 | 1.8467 / 23.8 |  |
| 9 | 3.381 | 0.1 | air |  |
| 10 | -7.815 | 0.23 | 1.713 / 53.9 |  |
| 11 | -1.669 | 0.01 | air |  |
| 12 | 2.527 | 0.42 | 1.4875 / 70.2 |  |
| 13 | -2.567 | 0.01 | air |  |
| 14 | 2.075 | 0.33 | 1.4875 / 70.2 |  |
| 15 | -26.516 | 0.54 | air |  |
| 16 | infinity | 1.54 | 1.5163 / 64.1 | plane plate |
| 17 | infinity | -0.004213471 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.2587E-02 | 9.0505E-01 | -1.7954E+00 | 1.5571E+00 | 2.9342E-02 | -2.8488E+00 | 3.9593E+00 | -1.7344E+00 |
| 2 | -1 | 2.0816E-01 | -3.2884E-01 | 1.8767E+00 | -3.8663E+00 | 8.9353E-01 | 3.5654E+00 | -5.7169E+00 | 3.0627E+00 |
| 3 | 0 | 0 | -5.166E-01 | -2.5239E-01 | 5.0526E-01 | 5.6154E-01 | 1.4494E-02 | -4.5202E-01 | -1.8101E-01 |
| 4 | -1 | 0 | -4.2206E-01 | 4.8631E-01 | -1.2231E-01 | 4.7472E-02 | 1.1832E+00 | 1.4333E+00 | -2.1683E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The spaces are printed with two decimals only, so the calculated focal length can differ by up to
  1 %.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
