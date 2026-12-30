# Zoom lens, 5 elements, 4.6 to 8.7 mm, f/3.9 to 5.9

- lens: US7145732B2/example-5
- source: US7145732B2
- example: Example 5, tables 5, 10 and 11 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.6 to 8.7
- f_number: 3.9 to 5.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom optical system, imaging lens unit,
and digital apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 4.6 to 8.7
mm at f/3.9 to 5.9. The table gives 2 positions.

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

| position | focal length | F-number | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.6 | 3.9 | 3.926 | 1 | 2.29 | 0.5233445 |
| 2 | 8.7 | 5.9 | 0.5 | 5.239 | 1.477 | 0.501426 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.329 | 0.8 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 5.233 | 0.726 | air | asphere |
| 3 | 20.274 | 0.8 | 1.5834 / 30.23 | element 2, asphere |
| 4 | -33.382 | d4 | air | asphere |
| 5 | infinity | 0.2 | air | stop |
| 6 | 2.465 | 1.771 | 1.53048 / 55.72 | element 3, asphere |
| 7 | -2.541 | 0.2 | air | asphere |
| 8 | -7.837 | 0.893 | 1.5834 / 30.23 | element 4, asphere |
| 9 | 1.975 | d9 | air | asphere |
| 10 | 36.047 | 1.594 | 1.53048 / 55.72 | element 5, asphere |
| 11 | -5.738 | d11 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 | plate |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 4.01E-03 | -5.63E-04 | 2.09E-05 | -8.22E-07 | 1.32E-07 |
| 2 | 0 | 6.19E-03 | 3.48E-04 | -3.83E-04 | 2.39E-05 | 0 |
| 3 | 0 | 2.19E-03 | -1.14E-03 | -1.49E-04 | 1.11E-04 | -1.28E-05 |
| 4 | 0 | -5.81E-04 | -1.9E-03 | 3.32E-04 | 5.21E-05 | -1.02E-05 |
| 6 | 0 | -7.78E-03 | -3.28E-03 | 4.14E-04 | -1.18E-03 | 0 |
| 7 | 0 | 2.36E-02 | -1.59E-02 | 1.12E-03 | -1.08E-04 | 0 |
| 8 | 0 | -2.26E-02 | -6.47E-03 | -4.16E-03 | 1.22E-03 | 0 |
| 9 | 0 | -4.04E-02 | 1.16E-02 | -4.67E-03 | 5.95E-04 | 0 |
| 10 | 0 | 6.51E-04 | -2.99E-04 | 3.24E-05 | -1.33E-06 | 0 |
| 11 | 0 | 2.7E-03 | -5.94E-04 | 5.17E-05 | -1.82E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6 | mm | 0.0184 | printed | Example 5, tables 5, 10 and 11 in text.md |
| f_2 | focal length | position 2 | 8.7 | mm | 0.0348 | printed | Example 5, tables 5, 10 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
