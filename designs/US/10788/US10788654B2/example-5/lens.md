# Projection zoom lens with an image inside, 23 elements, 1 to 1.7 mm, f/2 to 2.64

- lens: US10788654B2/example-5
- source: US10788654B2
- example: Example 5, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.7
- f_number: 2 to 2.64
- half_field_deg: 68.7 to 56.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 23 elements with 4 aspheric surfaces. The
focal length is 1 to 1.7 mm at f/2 to 2.64, with a half field of 68.7 to 56.8 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 35.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d22 | d29 | d31 | d39 | d41 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 68.7 | 7 | 8.61 | 0.11 | 2.12 | 1.67 | 115.539 |
| 2 | 1.37 | 2.31 | 62.2 | 7.78 | 4.32 | 0.82 | 1.36 | 5.24 | 115.539 |
| 3 | 1.7 | 2.64 | 56.8 | 8.48 | 1.7 | 0.95 | 0.28 | 8.12 | 115.539 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.3188 | 0.9998 | 1.53158 / 55.08 | asphere |
| 2 | -5.5047 | 0.83 | air | asphere |
| 3 | 15.6682 | 0.3127 | 1.60311 / 60.64 |  |
| 4 | 3.4596 | 1.0972 | air |  |
| 5 | 6.317 | 0.2999 | 1.58913 / 61.13 |  |
| 6 | 2.5247 | 1.8485 | air |  |
| 7 | -26.7653 | 2.2221 | 1.80518 / 25.42 |  |
| 8 | -11.6982 | 1.3708 | air |  |
| 9 | -13.4549 | 2.6662 | 1.80809 / 22.76 |  |
| 10 | -5.423 | 0.7012 | air |  |
| 11 | 11.2063 | 1.9115 | 1.43875 / 94.66 |  |
| 12 | -4.6487 | 0.2443 | 1.84666 / 23.78 |  |
| 13 | -6.6346 | 0.0445 | air |  |
| 14 | 39.3489 | 0.2443 | 1.84666 / 23.78 |  |
| 15 | 4.5391 | 2.4093 | 1.497 / 81.61 |  |
| 16 | -9.7022 | 1.023 | air |  |
| 17 | -5.0527 | 1.1324 | 1.51007 / 56.24 | asphere |
| 18 | -4.1474 | 2.3512 | air | asphere |
| 19 | 8.4822 | 2.6683 | 1.7725 / 49.60 |  |
| 20 | -23.9302 | 0.6082 | air |  |
| 21 | -12.4171 | 0.2666 | 1.80518 / 25.42 |  |
| 22 | -69.4243 | d22 | air |  |
| 23 | -7.172 | 0.3333 | 1.48749 / 70.24 |  |
| 24 | 20.0426 | 0.702 | air |  |
| 25 | 637.8241 | 2.3891 | 1.78472 / 25.68 |  |
| 26 | -8.7613 | 0.1818 | air |  |
| 27 | 8.7296 | 3.2784 | 1.8 / 29.84 |  |
| 28 | -10.0996 | 0.8886 | 1.80518 / 25.42 |  |
| 29 | 8.2334 | d29 | air |  |
| 30 | 12.9537 | 0.889 | 1.7725 / 49.60 |  |
| 31 | -33.7486 | d31 | air |  |
| 32 | 4.6054 | 1.2283 | 1.804 / 46.58 |  |
| 33 | -19.6917 | 0.2868 | 1.64769 / 33.79 |  |
| 34 | 2.9766 | 1.6916 | air |  |
| 35 | infinity | 0.9413 | air | stop |
| 36 | -3.0396 | 0.417 | 1.85478 / 24.80 |  |
| 37 | -64.5688 | 0.0445 | air |  |
| 38 | -3399.263 | 1.0302 | 1.53775 / 74.70 |  |
| 39 | -3.4574 | d39 | air |  |
| 40 | 18.2799 | 1.0408 | 1.497 / 81.61 |  |
| 41 | -11.681 | d41 | air |  |
| 42 | 11.8555 | 1.0117 | 1.89286 / 20.36 |  |
| 43 | -63.5324 | 2.2219 | air |  |
| 44 | infinity | 5.5548 | 1.51633 / 64.14 | plane plate |
| 45 | infinity | 0.1111 | air |  |
| 46 | infinity | 0.6666 | 1.48749 / 70.24 | plane plate |
| 47 | infinity | 0.0329 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.86562326 | -2.469260251971E-02 | 4.835257716511E-02 | -1.185839284652E-02 | -1.243469334833E-03 | 1.005632385034E-03 | -7.625315890912E-05 | -3.805589013108E-05 | 7.294945444903E-06 | 5.152873699224E-07 | -2.393114748042E-07 | 7.04292484651E-09 | 3.770456654668E-09 | -3.289566219527E-10 | -2.465787614414E-11 | 4.072776810336E-12 | -2.061972556116E-14 | -1.765340195683E-14 | 7.046481384408E-16 |
| 2 | -0.58505201 | -1.578798615842E-02 | 2.714622761074E-02 | -9.628464746713E-05 | -3.234815309111E-03 | 4.747975972453E-04 | 1.306199805396E-04 | -2.791306805025E-05 | -4.108907042915E-06 | 1.130464202084E-06 | 6.540108376477E-08 | -2.677767023931E-08 | -5.291755492941E-10 | 4.297815218409E-10 | -6.438073413297E-12 | -3.725292201682E-12 | 1.338975362919E-13 | 1.516329136853E-14 | -8.1952581566E-16 |
| 17 | 0 | -2.178719411121E-03 | 1.357062303123E-02 | 9.880110959183E-06 | -3.704958256788E-03 | 2.702136515647E-03 | 8.599781756034E-05 | -8.056573893219E-04 | 1.444248867815E-04 | 1.32140028118E-04 | -4.392749162597E-05 | -9.387830962813E-06 | 5.155115401098E-06 | 1.10504734766E-07 | -2.790777014878E-07 | 1.793443197519E-08 | 5.961155113319E-09 | -6.29866815972E-10 | -1.120633144872E-11 |
| 18 | 0 | 4.410887061653E-03 | 4.281982317448E-05 | 1.371156372682E-02 | -7.128460006327E-03 | -7.14630584862E-04 | 2.692363046987E-03 | -7.755248703377E-04 | -3.765803645595E-04 | 2.337384073169E-04 | 5.720324826306E-08 | -2.453094129934E-05 | 3.924083095456E-06 | 9.582809658166E-07 | -2.944252263445E-07 | -6.381438042911E-11 | 6.498587498284E-09 | -5.387144068961E-10 | 8.279664835979E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 17 |
| f_2 | focal length | position 2 | 1.37 | mm | 0.00548 | printed | Table 17 |
| f_3 | focal length | position 3 | 1.7 | mm | 0.0068 | printed | Table 17 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
