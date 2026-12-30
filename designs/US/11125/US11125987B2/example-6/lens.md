# Projection lens with an image inside, 19 elements, 1 mm, f/1.6

- lens: US11125987B2/example-6
- source: US11125987B2
- example: Example 6, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 1.6
- half_field_deg: 70.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 19 elements with 6 aspheric surfaces. The
focal length is 1 mm at f/1.6, with a half field of 70.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 121.4 from surface 1.
- Stop: surface 28.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.8571 | 0.8488 | 1.53158 / 55.08 | asphere |
| 2 | -8.2981 | 3.4286 | air | asphere |
| 3 | 15.6205 | 0.3858 | 1.834 / 37.16 |  |
| 4 | 4.4969 | 2.1774 | air |  |
| 5 | 24.2091 | 0.2829 | 1.83481 / 42.74 |  |
| 6 | 4.2319 | 4.9124 | air |  |
| 7 | -5.5308 | 2.5515 | 1.60311 / 60.64 |  |
| 8 | -9.5531 | 0.5098 | air |  |
| 9 | infinity | 1.7413 | 1.48749 / 70.44 |  |
| 10 | -7.8461 | 0.9488 | air |  |
| 11 | 14.699 | 1.1009 | 1.80518 / 25.46 |  |
| 12 | 75.1118 | 11.2992 | air |  |
| 13 | 11.5142 | 3.0531 | 1.58313 / 59.37 |  |
| 14 | -7.0887 | 0.2701 | 1.84667 / 23.79 |  |
| 15 | -35.256 | 0.0514 | air |  |
| 16 | infinity | 0.2906 | 1.84667 / 23.79 |  |
| 17 | 6.9385 | 3.5598 | 1.48749 / 70.44 |  |
| 18 | -10.0146 | 0.0772 | air |  |
| 19 | -11.6678 | 1.0546 | 1.51007 / 56.24 | asphere |
| 20 | -6.175 | 13.5729 | air | asphere |
| 21 | 21.7259 | 2.4898 | 1.5168 / 64.20 |  |
| 22 | -21.7259 | 10.1185 | air |  |
| 23 | -6.0808 | 0.9774 | 1.51007 / 56.24 | asphere |
| 24 | -6.267 | 4.5217 | air | asphere |
| 25 | 20.2149 | 2.6287 | 1.83481 / 42.74 |  |
| 26 | -8.17 | 0.2855 | 1.80518 / 25.46 |  |
| 27 | -22.1437 | 5.3859 | air |  |
| 28 | infinity | 1.0623 | air | stop |
| 29 | -4.3426 | 0.3087 | 1.84667 / 23.79 |  |
| 30 | 16.4776 | 0.0183 | air |  |
| 31 | 18.2604 | 1.8673 | 1.48749 / 70.44 |  |
| 32 | -5.6543 | 1.7876 | air |  |
| 33 | infinity | 1.7619 | 1.48749 / 70.44 |  |
| 34 | -6.682 | 0.2598 | air |  |
| 35 | 10.3973 | 1.2243 | 1.80518 / 25.46 |  |
| 36 | infinity | 3.1269 | air |  |
| 37 | infinity | 7.7402 | 1.5168 / 64.20 | plane plate |
| 38 | infinity | 0.0429 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.534602989 | 4.41588815E-02 | -4.44842172E-04 | -2.3571615E-03 | 2.82162329E-04 | 4.52974801E-05 | -9.3139191E-06 | -4.39796856E-07 | 1.68438416E-07 | -1.26291212E-10 | -1.79919532E-09 | 4.67203905E-11 | 1.15610664E-11 | -4.7936045E-13 | -4.17565489E-14 | 2.17631331E-15 | 6.49952122E-17 | -3.93247558E-18 | 2.82311452E-21 |
| 2 | -3.99394974 | 5.37701658E-02 | -2.00987958E-02 | 1.25065914E-02 | -5.16554571E-03 | 9.72821213E-04 | -3.34967083E-05 | -1.44651319E-05 | 1.77491054E-06 | -7.30888324E-08 | 1.73442401E-08 | -1.48625471E-09 | -3.04207065E-10 | 8.88022477E-12 | 1.16943716E-11 | -1.78574694E-12 | 1.07248437E-13 | -2.5984862E-15 | 1.14324796E-17 |
| 19 | -4.18695525 | 0 | 6.12198632E-04 | -1.44395234E-04 | 2.81201916E-04 | -1.51554354E-04 | -2.49014766E-06 | 2.03060244E-05 | -4.33605781E-06 | -9.6476051E-07 | 4.58043064E-07 | 1.9882049E-09 | -2.03535932E-08 | 1.2411629E-09 | 4.36306991E-10 | -3.33503826E-11 | -4.60632068E-12 | 2.10731427E-13 | 2.8576674E-14 |
| 20 | -0.359421768 | 0 | 1.63126964E-03 | 5.00272556E-04 | -2.19593632E-04 | 1.68146572E-06 | 2.28584774E-05 | -6.02039291E-06 | -1.74260176E-06 | 7.36259753E-07 | 7.22294587E-08 | -4.19737968E-08 | -1.3491638E-09 | 1.2649315E-09 | 2.14937787E-12 | -1.95520674E-11 | 2.85673724E-13 | 1.22706849E-13 | -3.06109276E-15 |
| 23 | 0.01628889 | 0 | 1.69404176E-03 | 9.92804167E-04 | -4.81900268E-04 | 2.13778804E-05 | 5.50790405E-05 | -1.52329771E-05 | -2.31912652E-06 | 1.39996322E-06 | -7.54682221E-09 | -6.13715799E-08 | 4.03631136E-09 | 1.43925402E-09 | -1.42773952E-10 | -1.72173569E-11 | 2.14032043E-12 | 8.13185348E-14 | -1.24023377E-14 |
| 24 | 0.02166325 | 0 | 1.71954692E-03 | 4.78048827E-05 | 1.06326334E-04 | -4.02755832E-05 | -2.13249353E-05 | 1.160402E-05 | 4.11600396E-07 | -1.14420462E-06 | 1.0745681E-07 | 5.6185076E-08 | -8.99347678E-09 | -1.48350867E-09 | 3.09111492E-10 | 2.00984507E-11 | -5.0904961E-12 | -1.09210877E-13 | 3.31189761E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 24 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
