# Zoom lens for a digital camera with plastic lenses, 6.3-18 mm, f/2.82-4.9, example 6

- lens: US6977778B2/example-6
- source: US6977778B2
- example: Example 6, table 6 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.3 to 17.96
- f_number: 2.82 to 4.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Image-taking apparatus". It has 8
elements and 7 aspheric surfaces. The focal length is 6.3 to 17.96 mm at f/2.82 to 4.9. The table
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
| 1 | 6.3 | 2.82 | 16.487 | 1.113 | 8.773 | 0.5880827 |
| 2 | 10.64 | 3.69 | 8.175 | 10.432 | 5.406 | 0.5869082 |
| 3 | 17.96 | 4.9 | 1.98 | 19.676 | 4.491 | 0.582719 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25 | 1.8 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 5.56 | 3.2 | air | asphere |
| 3 | 10.435 | 2.4 | 1.62017 / 24.01 | element 2 |
| 4 | 24.828 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 7.9 | 3.021 | 1.53048 / 55.72 | element 3, asphere |
| 7 | -18.816 | 1.105 | air |  |
| 8 | 24.905 | 1.747 | 1.84666 / 23.78 | element 4 |
| 9 | 6.5 | 1.086 | air |  |
| 10 | 27.546 | 1.536 | 1.53048 / 55.72 | element 5, asphere |
| 11 | -11.298 | d11 | air | asphere |
| 12 | -18.638 | 2.6 | 1.53048 / 55.72 | element 6, asphere |
| 13 | -10.5 | d13 | air | asphere |
| 14 | infinity | 0.5 | 1.54426 / 69.6 | element 7 |
| 15 | infinity | 1 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 | element 8 |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.5687902E-04 | -1.2374547E-05 | 1.2988854E-07 | -1.055562E-10 |
| 2 | 0 | 1.3716209E-05 | -9.1950299E-06 | -8.0543371E-07 | 0 |
| 6 | 0 | -4.9267353E-04 | -2.6116803E-06 | -4.0517655E-07 | 1.5058552E-08 |
| 10 | 0 | 6.7619292E-05 | 1.9818573E-05 | 2.1955253E-06 | 0 |
| 11 | 0 | -2.2249106E-04 | 1.1659038E-06 | 1.728275E-06 | 0 |
| 12 | 0 | -5.8296207E-04 | -5.6813869E-06 | 8.0719309E-07 | 0 |
| 13 | 0 | -3.2961992E-04 | -4.760593E-06 | 5.3506872E-07 | 8.2654839E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.3 | mm | 0.0252 | printed | Example 6, table 6 in text.md |
| f_2 | focal length | position 2 | 10.64 | mm | 0.0426 | printed | Example 6, table 6 in text.md |
| f_3 | focal length | position 3 | 17.96 | mm | 0.0718 | printed | Example 6, table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- epsilon in the patent is 1 + K; K here is epsilon - 1 (0 everywhere).
- The last block is the filter and cover plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
