# Projection zoom lens with an image inside, 24 elements, 1 to 1.1 mm, f/2.3 to 2.38

- lens: US11796824B2/example-1
- source: US11796824B2
- example: Example 1, in text.md
- type: projection lens
- elements: 24
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.1
- f_number: 2.3 to 2.38
- half_field_deg: 68.6 to 66.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Image forming optical
system, projection type display device, and imaging apparatus". It has 24 elements with 4 aspheric
surfaces. The focal length is 1 to 1.1 mm at f/2.3 to 2.38, with a half field of 68.6 to 66.8
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 31.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d24 | d27 | d41 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.3 | 68.6 | 19.0617 | 2.6127 | 0.4426 |
| 2 | 1.1 | 2.38 | 66.8 | 17.7617 | 3.0748 | 1.2805 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.6284 | 1.1212 | 1.53158 / 55.08 | asphere |
| 2 | -84.1523 | 0.8303 | air | asphere |
| 3 | 10.3688 | 0.3604 | 1.7725 / 49.60 |  |
| 4 | 4.6543 | 0.8971 | air |  |
| 5 | 6.4853 | 0.2503 | 1.84666 / 23.78 |  |
| 6 | 3.7121 | 1.0193 | air |  |
| 7 | 6.8064 | 0.2202 | 1.7725 / 49.60 |  |
| 8 | 2.8709 | 3.575 | air |  |
| 9 | -4.0765 | 1.3617 | 1.48749 / 70.44 |  |
| 10 | -14.7311 | 0.095 | air |  |
| 11 | -9.671 | 1.485 | 1.51742 / 52.43 |  |
| 12 | -6.2153 | 0.4064 | air |  |
| 13 | 17.7119 | 1.001 | 1.80518 / 25.45 |  |
| 14 | -67.467 | 0.1001 | air |  |
| 15 | infinity | 2.4026 | 1.7725 / 49.60 |  |
| 16 | -11.8008 | 8.636 | air |  |
| 17 | 7.624 | 2.4963 | 1.497 / 81.61 |  |
| 18 | -7.624 | 0.2603 | 1.84666 / 23.78 |  |
| 19 | 5.9111 | 3.1627 | 1.59282 / 68.62 |  |
| 20 | -9.0685 | 0.9015 | air |  |
| 21 | -11.2155 | 0.8009 | 1.51633 / 64.06 | asphere |
| 22 | -7.8084 | 5.3286 | air | asphere |
| 23 | 13.7044 | 1.7017 | 1.84666 / 23.78 |  |
| 24 | -153.9463 | d24 | air |  |
| 25 | 9.6679 | 0.2002 | 1.84666 / 23.78 |  |
| 26 | 4.4636 | 1.5707 | 1.8061 / 33.27 |  |
| 27 | -99.8276 | d27 | air |  |
| 28 | 97.0505 | 0.1802 | 1.84666 / 23.78 |  |
| 29 | 4.2798 | 0.963 | 1.51633 / 64.14 |  |
| 30 | infinity | 1.3725 | air |  |
| 31 | infinity | 0.3531 | air | stop |
| 32 | 8.8092 | 0.6701 | 1.76182 / 26.52 |  |
| 33 | -13.7746 | 2.416 | air |  |
| 34 | -4.5369 | 0.1802 | 1.717 / 47.93 |  |
| 35 | -21.6574 | 0.841 | 1.6516 / 58.55 |  |
| 36 | -3.6512 | 0.489 | air |  |
| 37 | -3.2573 | 0.2002 | 1.83481 / 42.72 |  |
| 38 | 7.2958 | 1.3105 | 1.497 / 81.61 |  |
| 39 | -6.1809 | 0.2269 | air |  |
| 40 | 28.5795 | 1.5595 | 1.497 / 81.54 |  |
| 41 | -4.7364 | d41 | air |  |
| 42 | 64.79 | 0.6898 | 1.84666 / 23.78 |  |
| 43 | -19.4998 | 2.572 | air |  |
| 44 | infinity | 4.605 | 1.51633 / 64.14 | plane plate |
| 45 | infinity | 0.6007 | 1.48749 / 70.44 | plane plate |
| 46 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.225113995 | 4.078206970971E-02 | -1.029611586261E-02 | 1.219136602448E-03 | 7.714348774718E-04 | -4.381220874062E-04 | 6.695836100525E-05 | 1.289009157126E-05 | -5.708132173552E-06 | 2.767828465335E-07 | 1.575891744475E-07 | -2.217430364705E-08 | -1.632025351915E-09 | 4.787132738025E-10 | -4.346528470295E-12 | -4.609643139421E-12 | 2.07643395672E-13 | 1.701779024468E-14 | -1.119044791823E-15 |
| 2 | -1.000006476 | 4.562913857034E-02 | -1.768296231952E-02 | 4.239787472868E-03 | -2.036276994739E-04 | -1.043807372894E-04 | -3.38844702399E-06 | 1.091638561105E-05 | -2.162827114907E-06 | -5.970808317124E-08 | 8.779653526991E-08 | -1.093639086946E-08 | -9.547105310545E-10 | 3.351230658192E-10 | -9.882660693808E-12 | -3.997514614556E-12 | 2.911775256315E-13 | 1.731115657627E-14 | -1.697873713881E-15 |
| 21 | 0 | 0 | 5.004136573258E-03 | 6.851533989804E-04 | -5.556502579869E-04 | -8.979456838413E-05 | 6.148823443573E-05 | -7.939843137776E-06 | -2.719689149477E-06 | 2.522233658455E-06 | -3.214118403069E-07 | -2.28273365274E-07 | 4.941465422734E-08 | 1.000876394834E-08 | -2.635856040005E-09 | -2.155975064582E-10 | 6.448809896854E-11 | 1.820931611667E-12 | -6.073143246275E-13 |
| 22 | 0 | 7.432616553791E-19 | 6.875092512127E-03 | -6.081134384892E-04 | 4.662125312569E-04 | -1.895052830154E-04 | -1.216344007716E-04 | 5.710218424336E-05 | 6.034489517835E-06 | -5.508727031167E-06 | 7.742392811421E-08 | 2.640486319894E-07 | -1.580023601232E-08 | -6.740951807475E-09 | 5.010322547961E-10 | 8.612497299081E-11 | -5.687116800705E-12 | -4.185687874198E-13 | 1.193683407097E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 1 | mm | 0.004 | printed | Table 1 |
| f_2 | focal length (absolute value) | position 2 | 1.1 | mm | 0.0044 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
