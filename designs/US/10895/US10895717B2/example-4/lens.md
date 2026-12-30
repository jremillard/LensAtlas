# Projection zoom lens with an image inside, 19 elements, 4.5 to 4.53 mm, f/2.39

- lens: US10895717B2/example-4
- source: US10895717B2
- example: Example 4, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 4.5 to 4.53
- f_number: 2.39
- half_field_deg: 65.2 to 65.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 19 elements with 4 aspheric surfaces. The
focal length is 4.5 to 4.53 mm at f/2.39, with a half field of 65.2 to 65.1 degrees. The table gives
2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 27. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d12 | d14 | d16 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 4.5 | 2.39 | 65.2 | 1.326 | 13.775 | 23.863 | 901.139 |
| 2 | 4.53 | 2.39 | 65.1 | 1.366 | 13.551 | 24.047 | infinity |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.9226 | 2.561 | 1.53158 / 55.08 | asphere |
| 2 | -23.3251 | 5.68 | air | asphere |
| 3 | 32.9998 | 2.442 | 1.53158 / 55.08 | asphere |
| 4 | 55.5286 | 3.403 | air | asphere |
| 5 | 26.6887 | 1.134 | 1.90525 / 35.04 |  |
| 6 | 13.7016 | 5.627 | air |  |
| 7 | 21.9306 | 1.514 | 1.90366 / 31.31 |  |
| 8 | 11.614 | 7.487 | air |  |
| 9 | -34.6213 | 2.941 | 1.80518 / 25.46 |  |
| 10 | -28.6761 | 0.534 | air |  |
| 11 | -25.5937 | 1.772 | 1.744 / 44.79 |  |
| 12 | 23.3926 | d12 | air |  |
| 13 | 63.7235 | 7.229 | 1.6727 / 32.10 |  |
| 14 | -32.3355 | d14 | air |  |
| 15 | 43.6151 | 8.509 | 1.717 / 47.93 |  |
| 16 | -42.4737 | d16 | air |  |
| 17 | 93.5718 | 7.933 | 1.62299 / 58.16 |  |
| 18 | -15.4036 | 2.797 | 1.80518 / 25.46 |  |
| 19 | 21.9832 | 4.977 | 1.497 / 81.61 |  |
| 20 | -28.9068 | 3.574 | air |  |
| 21 | 63.3463 | 4.438 | 1.7725 / 49.60 |  |
| 22 | -89.5368 | 47.341 | air |  |
| 23 | 45.4377 | 6.807 | 1.6779 / 55.34 |  |
| 24 | -151.734 | 50.267 | air |  |
| 25 | 291.1131 | 5.004 | 1.51633 / 64.14 |  |
| 26 | -19.2917 | 1.37 | 1.72047 / 34.71 |  |
| 27 | -39.9355 | 32.502 | air |  |
| 28 | -50.0452 | 5.523 | 1.85026 / 32.27 |  |
| 29 | 38.1667 | 5.526 | 1.497 / 81.54 |  |
| 30 | -41.5666 | 0.476 | air |  |
| 31 | 49.7582 | 7.658 | 1.497 / 81.61 |  |
| 32 | -55.2522 | 0.15 | air |  |
| 33 | 63.0602 | 3.587 | 1.89286 / 20.36 |  |
| 34 | 6283.766 | 12.76 | air |  |
| 35 | infinity | 49.915 | 1.51633 / 64.14 | plane plate |
| 36 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.380143341 | 7.112400844E-03 | -4.366604776E-04 | -2.646669163E-06 | 1.507464925E-06 | -4.405474393E-08 | -1.992821613E-09 | 1.185829986E-10 | 7.17424077E-13 | -1.459713579E-13 | 1.050120155E-15 | 1.000435274E-16 | -1.429164205E-18 | -3.918625686E-20 | 7.48133578E-22 | 8.196066817E-24 | -1.881861998E-25 | -7.089378466E-28 | 1.8813995E-29 |
| 2 | -5.160402703 | 7.188934392E-03 | -5.192323468E-04 | 6.392872619E-06 | -5.829837249E-07 | 1.84062574E-07 | -9.892154236E-09 | -1.142219181E-10 | 2.17520062E-11 | -2.414942321E-13 | -2.139295099E-14 | 4.297113144E-16 | 1.388086077E-17 | -4.254078796E-19 | -1.608219379E-21 | 9.534378141E-23 | 1.417819382E-24 | -4.532233316E-26 | 2.505015332E-28 |
| 3 | -0.016091508 | -7.535280144E-04 | -1.424177435E-05 | 3.900378831E-06 | 2.089845379E-08 | -8.486141937E-09 | -1.891225711E-11 | 1.018971635E-11 | 1.010838134E-14 | -7.380197047E-15 | -2.226616193E-18 | 3.296325427E-18 | -4.869684725E-22 | -8.859463781E-22 | 3.982138319E-25 | 1.310965954E-25 | -8.463878978E-29 | -8.192194049E-30 | 6.245359343E-33 |
| 4 | 0.416516624 | -1.812429684E-03 | 2.265257895E-04 | 2.220534795E-06 | -1.004943708E-06 | 1.521219978E-08 | 2.637785222E-09 | -5.50896164E-11 | -4.240552471E-12 | 8.275646245E-14 | 4.29550761E-15 | -6.815867569E-17 | -2.748827692E-18 | 3.201580804E-20 | 1.076968563E-21 | -8.044355827E-24 | -2.356455479E-25 | 8.392120484E-28 | 2.204439623E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 4.5 | mm | 0.018 | printed | Table 10 |
| f_2 | focal length (absolute value) | position 2 | 4.53 | mm | 0.0181 | printed | Table 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- Printed with a fault: "7.112400844-03" is read as 7.112400844E-03.
- The table was read by an AI from the text of the patent and traced before it was taken.
