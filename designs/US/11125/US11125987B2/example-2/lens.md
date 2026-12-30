# Projection zoom lens with an image inside, 21 elements, 1 to 1.1 mm, f/2 to 2.11

- lens: US11125987B2/example-2
- source: US11125987B2
- example: Example 2, in text.md
- type: projection lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.1
- f_number: 2 to 2.11
- half_field_deg: 70.7 to 68.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 21 elements with 6 aspheric surfaces. The
focal length is 1 to 1.1 mm at f/2 to 2.11, with a half field of 70.7 to 68.9 degrees. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 32.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d10 | d12 | d24 | d26 | d29 | d31 | d37 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 70.7 | 0.5658 | 6.5764 | 1.959 | 2.3768 | 3.1126 | 0.2468 | 2.9317 | 0.8773 | 118.1 |
| 2 | 1.1 | 2.11 | 68.9 | 0.5658 | 6.5764 | 1.959 | 0.9137 | 3.3231 | 0.6277 | 2.1693 | 2.5114 | 118.1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.9527 | 1.1116 | 1.53158 / 55.08 | asphere |
| 2 | -5.8094 | 1.9931 | air | asphere |
| 3 | 14.6679 | 0.494 | 1.8919 / 37.13 |  |
| 4 | 4.4823 | 1.3174 | air |  |
| 5 | 8.2634 | 0.2717 | 1.83481 / 42.72 |  |
| 6 | 3.5207 | 2.4712 | air |  |
| 7 | -5.6927 | 1.4761 | 1.65844 / 50.88 |  |
| 8 | 14.6007 | d8 | air |  |
| 9 | 713.9718 | 1.3649 | 1.804 / 46.58 |  |
| 10 | -7.3678 | d10 | air |  |
| 11 | -14.9774 | 1.2439 | 1.48749 / 70.24 |  |
| 12 | -6.7905 | d12 | air |  |
| 13 | 10.8912 | 0.5643 | 1.80518 / 25.46 |  |
| 14 | 23.9103 | 9.3866 | air |  |
| 15 | 11.3413 | 2.5823 | 1.58913 / 61.13 |  |
| 16 | -7.2684 | 0.2468 | 1.84666 / 23.78 |  |
| 17 | 6.3768 | 3.4806 | 1.497 / 81.61 |  |
| 18 | -8.2345 | 0.2953 | air |  |
| 19 | -17.3522 | 0.951 | 1.51007 / 56.24 | asphere |
| 20 | -8.0176 | 4.0976 | air | asphere |
| 21 | 7.2581 | 1.2068 | 1.48749 / 70.24 |  |
| 22 | 11.9252 | 17.4724 | air |  |
| 23 | -6.8218 | 1.1187 | 1.51007 / 56.24 | asphere |
| 24 | -6.9482 | d24 | air | asphere |
| 25 | 24.0334 | 2.2473 | 1.804 / 46.58 |  |
| 26 | -25.1861 | d26 | air |  |
| 27 | 10.3251 | 0.2468 | 1.84666 / 23.78 |  |
| 28 | 4.7371 | 2.5917 | 1.56732 / 42.82 |  |
| 29 | -12.7042 | d29 | air |  |
| 30 | -17.3426 | 0.8478 | 1.84666 / 23.78 |  |
| 31 | -1448.4238 | d31 | air |  |
| 32 | infinity | 3.7339 | air | stop |
| 33 | -4.6604 | 0.247 | 1.804 / 46.58 |  |
| 34 | 10.0437 | 1.3452 | 1.497 / 81.61 |  |
| 35 | -6.8875 | 0.1578 | air |  |
| 36 | 46.2191 | 1.6984 | 1.497 / 81.61 |  |
| 37 | -5.4051 | d37 | air |  |
| 38 | 15.4436 | 1.0587 | 1.84666 / 23.78 |  |
| 39 | -48.8026 | 3.1125 | air |  |
| 40 | infinity | 6.1756 | 1.5168 / 64.20 | plane plate |
| 41 | infinity | 0.1376 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.62700196 | 5.67804728E-02 | -5.04642157E-03 | -2.23881633E-03 | 5.87591418E-04 | -4.12249386E-06 | -1.58491045E-05 | 1.52970864E-06 | 1.87406558E-07 | -3.55835351E-08 | -5.57100203E-10 | 3.92085012E-10 | -9.11556265E-12 | -2.3462237E-12 | 1.03472771E-13 | 7.37825726E-15 | -4.24147535E-16 | -9.61468443E-18 | 6.43334072E-19 |
| 2 | -3.13211584 | 6.21093044E-02 | -1.76089035E-02 | 6.16920637E-03 | -1.82356441E-03 | 3.18738133E-04 | -2.61780227E-05 | -1.39706368E-06 | 6.65853936E-07 | -7.65007833E-08 | 1.89984498E-09 | 5.26834997E-10 | -5.03917443E-11 | -4.49432404E-12 | 1.36988053E-12 | -1.34703395E-13 | 7.06952824E-15 | -2.06744561E-16 | 2.84180934E-18 |
| 19 | -3.5970447 | 0 | 4.15755558E-03 | -2.51963604E-03 | -6.46207476E-04 | 3.44586559E-03 | -2.67747385E-03 | 7.81388077E-04 | 2.5501328E-05 | -7.11029051E-05 | 1.49674189E-05 | -4.13219054E-07 | -2.476599E-07 | 9.04754734E-08 | -2.84254672E-08 | 2.91295103E-09 | 5.46345472E-10 | -1.40321283E-10 | 8.36137214E-12 |
| 20 | -0.003587764 | 0 | 3.65203161E-03 | -8.17955595E-04 | 7.27651692E-04 | -8.69762905E-05 | 5.07174556E-05 | -1.53884028E-04 | 5.15177621E-05 | 2.12581973E-05 | -1.42104694E-05 | 9.40667835E-07 | 8.8094234E-07 | -1.74806182E-07 | -1.42214884E-08 | 6.32457358E-09 | -2.24931113E-10 | -6.82415658E-11 | 5.452654E-12 |
| 23 | -8.991e-06 | 0 | 2.11388542E-03 | -1.31472336E-04 | -8.03100538E-06 | 2.13490163E-05 | -7.07700246E-06 | -7.78323998E-07 | 5.99014366E-07 | -5.27311963E-09 | -2.19836295E-08 | 6.72687263E-10 | 3.82397045E-10 | -8.4254867E-12 | -2.52579693E-12 | 0 | 0 | 0 | 0 |
| 24 | -0.004305345 | 0 | 1.52197992E-03 | -1.10102245E-04 | 1.34203547E-05 | 1.53516052E-05 | -7.05676099E-06 | -5.55108426E-08 | 4.56263683E-07 | -3.10521565E-08 | -1.35683877E-08 | 9.99286496E-10 | 2.01470419E-10 | -9.29157227E-12 | -1.20266577E-12 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 6 |
| f_2 | focal length | position 2 | 1.1 | mm | 0.0044 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Misprint corrected: A5 of surface 24 is printed as -1.10102245E-14. With E-04, which fits the
  neighbouring surface, the picture is sharp over the whole field.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
