# Zoom lens for a digital camera with plastic lenses, 6.3-18 mm, f/2.85-4.9, example 3

- lens: US6977778B2/example-3
- source: US6977778B2
- example: Example 3, table 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.3 to 17.96
- f_number: 2.85 to 4.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Image-taking apparatus". It has
10 elements and 6 aspheric surfaces. The focal length is 6.3 to 17.96 mm at f/2.85 to 4.9. The table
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

| position | focal length | F-number | d4 | d13 | d19 |
|---|---|---|---|---|---|
| 1 | 6.3 | 2.85 | 16.407 | 5.634 | 1.254764 |
| 2 | 10.64 | 3.61 | 7.386 | 11.475 | 1.25536 |
| 3 | 17.96 | 4.9 | 2.04 | 21.34 | 1.25703 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30 | 1.8 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 5.697 | 3.2 | air | asphere |
| 3 | 10.514 | 2.4 | 1.84666 / 23.78 | element 2 |
| 4 | 16.914 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 7.9 | 2.74 | 1.53048 / 55.72 | element 3, asphere |
| 7 | -31.432 | 1 | air |  |
| 8 | 57.218 | 1.795 | 1.835 / 42.98 | element 4 |
| 9 | -5.982 | 0.01 | 1.514 / 42.83 | element 5 |
| 10 | -5.982 | 1.5 | 1.6727 / 32.17 | element 6 |
| 11 | 6.5 | 1.5 | air |  |
| 12 | 10.319 | 1.8 | 1.53048 / 55.72 | element 7, asphere |
| 13 | 51.261 | d13 | air | asphere |
| 14 | 20.473 | 2.6 | 1.53048 / 55.72 | element 8, asphere |
| 15 | -22.367 | 1.96 | air |  |
| 16 | infinity | 0.5 | 1.54426 / 69.6 | element 9 |
| 17 | infinity | 1 | air |  |
| 18 | infinity | 0.5 | 1.5168 / 64.2 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.4744945E-04 | -1.1591475E-05 | 1.1216973E-07 | 7.6497065E-11 |
| 2 | 0 | -6.47812E-05 | -1.0092577E-05 | -7.326179E-07 | 0 |
| 6 | 0 | -4.1852051E-04 | -2.7252435E-06 | -4.2991635E-07 | 8.0492163E-09 |
| 12 | 0 | -7.3806365E-04 | -2.5886647E-05 | -2.0251834E-06 | 0 |
| 13 | 0 | -4.5229979E-04 | -2.3849633E-05 | -1.3301782E-06 | 0 |
| 14 | 0 | -2.0237701E-04 | 2.0784626E-06 | -4.6895795E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.3 | mm | 0.0252 | printed | Example 3, table 3 in text.md |
| f_2 | focal length | position 2 | 10.64 | mm | 0.0426 | printed | Example 3, table 3 in text.md |
| f_3 | focal length | position 3 | 17.96 | mm | 0.0718 | printed | Example 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- epsilon in the patent is 1 + K; K here is epsilon - 1 (0 everywhere).
- A thin layer of cement (0.010 mm) is part of the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
