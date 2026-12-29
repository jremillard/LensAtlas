# Projection lens for a television tube, 66.44 mm, F/1

- lens: US5329363A/table-1
- source: US5329363A
- example: Table 1, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- half_field_deg: see the table
- magnification: see the table
- wavelength_um: 0.54607
- reading: AI

## Description

A lens for projection television, by U.S. Precision Lens, from the patent "Projection lens systems
having reduced spherochromatism". It throws the picture of a bright one-color tube on a large
screen. A weak front lens with aspheres corrects the errors of the wide beam, the lenses in the
middle do the work, and a strong negative lens stands at the tube. The first lens is of styrene,
which spreads the colors more than acrylic, and this keeps the sharpness equal for red and blue. The
table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | magnification | F-number | half field (deg) | d12 | object distance |
|---|---|---|---|---|---|---|
| 1 | 66.4406 | -0.1267 | 1.003 | 41.8 | 23.922 | 589.9412 |
| 2 | 66.7548 | -0.1128 | 1.006 | 41.8 | 23.433 | 657.5096 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.1396 | 8 | 1.59495 / 30.7 | asphere |
| 2 | 151.1157 | 8.74102 | air | asphere |
| 3 | -131.2703 | 10 | 1.49354 / 57.3 | asphere |
| 4 | -111.2819 | -3.3 | air | asphere |
| 5 | infinity | 3.8 | air |  |
| 6 | 69 | 20 | 1.64129 / 55.2 |  |
| 7 | -166.1969 | 0.5 | air |  |
| 8 | -153.333 | 6 | 1.49354 / 57.3 | asphere |
| 9 | -289.5144 | 2.19659 | air | asphere |
| 10 | infinity | 4 | air |  |
| 11 | -270.5104 | 7 | 1.49354 / 57.3 | asphere |
| 12 | -86.4218 | d12 | air | asphere |
| 13 | -40.6238 | 4 | 1.49534 / 57.3 | asphere |
| 14 | -38.7 | 9 | 1.43300 / 50.0 | cooling liquid |
| 15 | infinity | 13.1 | 1.56600 / 50.0 | glass of the tube |
| 16 | -350 | -0.00183 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.2136E-06 | -9.9619E-10 | 8.9552E-14 | 8.7857E-17 | 1.5777E-20 | -6.3718E-24 |
| 2 | 0 | -1.0042E-06 | 5.4612E-10 | -1.0657E-13 | 1.0915E-15 | -7.8015E-19 | 1.7184E-22 |
| 3 | 0 | 1.3087E-06 | 4.9028E-10 | -7.0885E-14 | -3.4999E-17 | -1.18E-21 | -1.532E-24 |
| 4 | 0 | 4.0901E-07 | -7.5018E-10 | 1.2274E-13 | 2.1116E-17 | 9.4434E-21 | -7.3495E-24 |
| 8 | 0 | 2.1083E-06 | 1.0001E-09 | -1.248E-12 | 3.7184E-16 | 6.9433E-19 | -4.9202E-22 |
| 9 | 0 | 2.5385E-06 | -5.6709E-10 | 2.2261E-13 | -6.2248E-16 | -7.4441E-19 | 4.7062E-22 |
| 11 | 0 | -6.3376E-07 | -3.2991E-09 | 1.0634E-11 | -1.6772E-14 | 1.0752E-17 | -2.0426E-21 |
| 12 | 0 | -4.592E-09 | 2.1818E-09 | -5.1313E-12 | 9.486E-15 | -8.6088E-18 | 3.6857E-21 |
| 13 | 0 | -9.5364E-06 | 2.2496E-08 | -4.3195E-11 | 3.816E-14 | -1.2814E-17 | -1.0806E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 66.4406 | mm | 0.1328812 | printed | Table 1 |
| magnification_1 | magnification | position 1 | -0.1267 |  | 0.000507 | printed | Table 1 |
| f_2 | focal length | position 2 | 66.7548 | mm | 0.1335096 | printed | Table 1 |
| magnification_2 | magnification | position 2 | -0.1128 |  | 0.000451 | printed | Table 1 |
| bf_2 | paraxial image from the last surface of the table | position 2 | -0.00183 | mm | 0.02 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 13: the index is printed as 1.49534, in all other tables as 1.49354. With the printed
  number the focal length is 66.446 mm, printed 66.441.
- F-number: the patent prints the working F-number for the close screen, 1.13 and 1.12. Here it is
  divided by 1 + magnification, which gives the F-number for a far object.
- Object distance: not printed. It follows from the printed magnification.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
