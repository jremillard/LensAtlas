# Projection lens, 5 elements, 1 mm, f/1.4

- lens: US8441736B2/example-1-2
- source: US8441736B2
- example: Example 1 2, in text.md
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
| 1 | 1.685 | 0.15 | 1.491 / 57.6 | asphere |
| 2 | 0.593 | 1.84 | air | asphere |
| 3 | infinity | 0.33 | air | mask, stop |
| 4 | 1.923 | 0.28 | 1.7859 / 44.2 |  |
| 5 | -13.003 | 1.36 | air |  |
| 6 | -0.99 | 0.06 | 1.8052 / 25.4 |  |
| 7 | 3.277 | 0.04 | air |  |
| 8 | 8.589 | 0.42 | 1.713 / 53.9 |  |
| 9 | -1.301 | 0.08 | air |  |
| 10 | 1.627 | 0.67 | 1.4875 / 70.2 | asphere |
| 11 | -1.473 | 0.44 | air | asphere |
| 12 | infinity | 1.54 | 1.5163 / 64.1 | plane plate |
| 13 | infinity | -0.009799 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.775E-01 | -5.304E-02 | -9.4883E-01 | 2.0753E+00 | -6.1589E-02 | -3.4207E+00 | 3.5552E+00 | -1.2508E+00 | 3.1349E-02 | 1.8511E-02 | 9.3023E-03 | 4.2719E-03 |
| 2 | -1 | -1.7977E-01 | -1.3226E-01 | 4.5679E-02 | -6.5947E-01 | 1.9822E+00 | 1.8447E+00 | -7.5943E+00 | 5.2847E+00 | -3.244E-01 | -1.9335E-01 | -1.0214E-01 | -5.0006E-02 |
| 10 | 0 | 0 | -6.3801E-02 | -4.761E-02 | 7.1195E-02 | -2.3106E-02 | -3.5377E-02 | -1.5617E-03 | 1.3692E-02 | 0 | 0 | 0 | 0 |
| 11 | 0 | 0 | 5.1114E-02 | 4.3203E-02 | -8.1379E-02 | 1.2553E-02 | 3.2207E-02 | -1.8315E-03 | -1.4982E-02 | 0 | 0 | 0 | 0 |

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
