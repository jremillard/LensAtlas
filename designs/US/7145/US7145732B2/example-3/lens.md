# Zoom lens, 5 elements, 4.6 to 8.7 mm, f/4.1 to 5.9

- lens: US7145732B2/example-3
- source: US7145732B2
- example: Example 3, tables 3, 10 and 11 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.6 to 8.7
- f_number: 4.1 to 5.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom optical system, imaging lens unit,
and digital apparatus". It has 5 elements and 9 aspheric surfaces. The focal length is 4.6 to 8.7 mm
at f/4.1 to 5.9. The table gives 2 positions.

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

| position | focal length | F-number | d4 | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 4.6 | 4.1 | 4.91 | 3.21 | 0.5194329 |
| 2 | 8.7 | 5.9 | 1.4 | 6.72 | 0.4688933 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.117 | 0.8 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 2.71 | 0.92 | air | asphere |
| 3 | 5.019 | 0.94 | 1.5834 / 30.23 | element 2, asphere |
| 4 | 9.119 | d4 | air | asphere |
| 5 | infinity | 0.2 | air | stop |
| 6 | 3.298 | 1.68 | 1.53048 / 55.72 | element 3, asphere |
| 7 | -2.242 | 0.2 | air | asphere |
| 8 | -7.837 | 1.38 | 1.5834 / 30.23 | element 4 |
| 9 | 2.526 | d9 | air | asphere |
| 10 | 7.66 | 1.36 | 1.53048 / 55.72 | element 5, asphere |
| 11 | 68.988 | 1.1 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 | plate |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.79E-03 | -5.63E-04 | 3.1E-05 | -1.46E-06 | 8.93E-08 |
| 2 | 0 | 2.7E-03 | -2.07E-04 | -2.8E-04 | 7.01E-06 | 0 |
| 3 | 0 | 3.39E-04 | -1.84E-03 | 4.13E-05 | 8.14E-05 | -8.7E-06 |
| 4 | 0 | -2.4E-03 | -2.9E-03 | 5.93E-04 | 9.05E-06 | -6.14E-06 |
| 6 | 0 | -1.37E-02 | -3.81E-03 | -3.52E-04 | -7.4E-04 | 0 |
| 7 | 0 | 2E-02 | -6.13E-03 | 6.12E-04 | -2.34E-04 | 0 |
| 9 | 0 | -1.3E-02 | 5.46E-03 | 1.24E-04 | -4.09E-04 | 0 |
| 10 | 0 | -2.68E-03 | 9.66E-05 | 2.6E-05 | -5.28E-07 | 0 |
| 11 | 0 | -4.79E-04 | -5.92E-04 | 1.03E-04 | -2.7E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6 | mm | 0.0184 | printed | Example 3, tables 3, 10 and 11 in text.md |
| f_2 | focal length | position 2 | 8.7 | mm | 0.0348 | printed | Example 3, tables 3, 10 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
