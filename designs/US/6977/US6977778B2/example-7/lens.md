# Zoom lens for a digital camera with plastic lenses, 6.3-18 mm, f/2.77-4.9, example 7

- lens: US6977778B2/example-7
- source: US6977778B2
- example: Example 7, table 7 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.3 to 17.96
- f_number: 2.77 to 4.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Image-taking apparatus". It has 8
elements and 7 aspheric surfaces. The focal length is 6.3 to 17.96 mm at f/2.77 to 4.9. The table
gives 3 positions.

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

| position | focal length | F-number | d4 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 6.3 | 2.77 | 16.151 | 1.162 | 8.836 | 0.5897502 |
| 2 | 10.64 | 3.71 | 8.449 | 11.714 | 4.414 | 0.5899205 |
| 3 | 17.96 | 4.9 | 1.974 | 20.715 | 3.473 | 0.5914635 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25 | 1.8 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 5.631 | 3.2 | air | asphere |
| 3 | 10.476 | 2.4 | 1.62017 / 24.01 | element 2 |
| 4 | 25.427 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 7.9 | 3.5 | 1.53048 / 55.72 | element 3, asphere |
| 7 | -15.453 | 0.981 | air |  |
| 8 | -150.324 | 1.275 | 1.62017 / 24.01 | element 4 |
| 9 | 7.278 | 1.055 | air |  |
| 10 | 36.37 | 1.453 | 1.53048 / 55.72 | element 5, asphere |
| 11 | -12.27 | d11 | air | asphere |
| 12 | -19.803 | 2.6 | 1.53048 / 55.72 | element 6, asphere |
| 13 | -10.5 | d13 | air | asphere |
| 14 | infinity | 0.5 | 1.54426 / 69.6 | element 7 |
| 15 | infinity | 1 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 | element 8 |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.6843192E-04 | -1.3048405E-05 | 1.628769E-07 | -5.458514E-10 |
| 2 | 0 | 6.268453E-05 | -1.0369037E-05 | -6.5389889E-07 | 0 |
| 6 | 0 | -4.4881137E-04 | -3.8180637E-06 | -3.9267352E-07 | 1.5576222E-08 |
| 10 | 0 | -1.4868E-05 | 2.5755382E-05 | 3.0151679E-06 | 0 |
| 11 | 0 | -6.6014131E-05 | 8.8971029E-06 | 3.0528981E-06 | 0 |
| 12 | 0 | -6.3415399E-04 | -1.0673603E-05 | 8.7414357E-07 | 0 |
| 13 | 0 | -3.803783E-04 | -9.2205726E-06 | 7.0526678E-07 | -2.3456065E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.3 | mm | 0.0252 | printed | Example 7, table 7 in text.md |
| f_2 | focal length | position 2 | 10.64 | mm | 0.0426 | printed | Example 7, table 7 in text.md |
| f_3 | focal length | position 3 | 17.96 | mm | 0.0718 | printed | Example 7, table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- epsilon in the patent is 1 + K; K here is epsilon - 1 (0 everywhere).
- The last block is the filter and cover plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
