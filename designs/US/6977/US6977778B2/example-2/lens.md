# Zoom lens for a digital camera with plastic lenses, 6.3-18 mm, f/2.83-4.9, example 2

- lens: US6977778B2/example-2
- source: US6977778B2
- example: Example 2, table 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.3 to 17.96
- f_number: 2.83 to 4.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Image-taking apparatus". It has 8
elements and 7 aspheric surfaces. The focal length is 6.3 to 17.96 mm at f/2.83 to 4.9. The table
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

| position | focal length | F-number | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 6.3 | 2.83 | 18.604 | 4.366 | 2.775 | 1.074478 |
| 2 | 10.64 | 3.54 | 6.886 | 8.076 | 3.106 | 1.073634 |
| 3 | 17.96 | 4.9 | 1.158 | 16.37 | 1.412 | 1.072036 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.214 | 1.8 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 6.703 | 3.5 | air | asphere |
| 3 | 11.18 | 2.4 | 1.62017 / 24.01 | element 2, asphere |
| 4 | 23.002 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 7.118 | 3.5 | 1.83481 / 42.72 | element 3 |
| 7 | -12.681 | 0.01 | 1.514 / 42.83 | element 4 |
| 8 | -12.681 | 1.2 | 1.80518 / 25.46 | element 5 |
| 9 | 8.691 | 1.2 | air |  |
| 10 | 5.234 | 1.8 | 1.53048 / 55.72 | element 6, asphere |
| 11 | 6.338 | d11 | air | asphere |
| 12 | 19.777 | 2.6 | 1.53048 / 55.72 | element 7, asphere |
| 13 | -33.303 | d13 | air | asphere |
| 14 | infinity | 1 | 1.54426 / 69.6 | element 8 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.5827515E-04 | -1.9707352E-05 | 2.7504984E-07 | -1.8864547E-09 |
| 2 | 0 | 5.2332489E-04 | -7.7608889E-06 | -6.5727495E-07 | 0 |
| 3 | 0 | 1.5198955E-05 | 4.7645959E-06 | -2.109283E-07 | 0 |
| 10 | 0 | -4.0606058E-04 | -5.054204E-05 | -6.9204997E-06 | 0 |
| 11 | 0 | 1.767578E-03 | -6.9367389E-06 | -1.0756071E-05 | 0 |
| 12 | 0 | -5.3378966E-04 | 4.0002221E-05 | -1.5785796E-06 | 0 |
| 13 | 0 | -4.4715137E-04 | 6.0968912E-06 | 1.1947368E-06 | -7.4835983E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.3 | mm | 0.0252 | printed | Example 2, table 2 in text.md |
| f_2 | focal length | position 2 | 10.64 | mm | 0.0426 | printed | Example 2, table 2 in text.md |
| f_3 | focal length | position 3 | 17.96 | mm | 0.0718 | printed | Example 2, table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- epsilon in the patent is 1 + K; K here is epsilon - 1 (0 everywhere).
- A thin layer of cement (0.010 mm) is part of the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
