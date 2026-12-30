# Projection zoom lens with an image inside, 23 elements, 1 to 1.8 mm, f/2 to 2.76

- lens: US10788654B2/example-1
- source: US10788654B2
- example: Example 1, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.8
- f_number: 2 to 2.76
- half_field_deg: 68.7 to 55.2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 23 elements with 4 aspheric surfaces. The
focal length is 1 to 1.8 mm at f/2 to 2.76, with a half field of 68.7 to 55.2 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 34.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d20 | d28 | d30 | d38 | d41 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 68.7 | 3.37 | 9.13 | 0.11 | 2.93 | 1.36 | 115.3288 |
| 2 | 1.42 | 2.35 | 61.3 | 3.28 | 4.31 | 2.21 | 1.74 | 5.36 | 115.3288 |
| 3 | 1.8 | 2.76 | 55.2 | 3.88 | 1.25 | 2.92 | 0.11 | 8.73 | 115.3288 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.4642 | 0.9174 | 1.53158 / 55.08 | asphere |
| 2 | -5.7566 | 0.846 | air | asphere |
| 3 | 15.3838 | 0.2994 | 1.804 / 46.58 |  |
| 4 | 3.9734 | 2.1694 | air |  |
| 5 | -54.5104 | 0.2994 | 1.62299 / 58.16 |  |
| 6 | 4.9057 | 1.1604 | air |  |
| 7 | -23.414 | 2.2177 | 1.80518 / 25.42 |  |
| 8 | -9.0295 | 6.6827 | air |  |
| 9 | -23.3515 | 0.9652 | 1.80809 / 22.76 |  |
| 10 | -7.8383 | 0.1183 | air |  |
| 11 | 13.5687 | 2.5313 | 1.43875 / 94.66 |  |
| 12 | -5.9854 | 0.2462 | 1.59551 / 39.24 |  |
| 13 | -10.3377 | 0.2559 | air |  |
| 14 | 35.436 | 0.2439 | 1.84666 / 23.78 |  |
| 15 | 5.1777 | 2.8697 | 1.497 / 81.61 |  |
| 16 | -10.0775 | 0.8014 | air |  |
| 17 | -5.931 | 0.851 | 1.51007 / 56.24 | asphere |
| 18 | -4.5631 | 11.0893 | air | asphere |
| 19 | 8.5158 | 3.482 | 1.804 / 46.58 |  |
| 20 | 14.9897 | d20 | air |  |
| 21 | -12.4621 | 0.3549 | 1.56732 / 42.82 |  |
| 22 | 10.8963 | 2.0673 | air |  |
| 23 | -20.3042 | 2.1414 | 1.6668 / 33.05 |  |
| 24 | -7.3929 | 0.0444 | air |  |
| 25 | 7.8537 | 2.8139 | 1.79952 / 42.22 |  |
| 26 | 66.4386 | 0.3797 | air |  |
| 27 | -97.7027 | 0.3327 | 1.60311 / 60.64 |  |
| 28 | 7.2803 | d28 | air |  |
| 29 | 27.3374 | 0.6463 | 1.788 / 47.37 |  |
| 30 | -29.3044 | d30 | air |  |
| 31 | 5.535 | 1.1604 | 1.804 / 46.58 |  |
| 32 | -13.4472 | 0.2241 | 1.6398 / 34.47 |  |
| 33 | 4.0001 | 2.1443 | air |  |
| 34 | infinity | 0.6653 | air | stop |
| 35 | -3.7727 | 0.2218 | 1.85478 / 24.80 |  |
| 36 | -34.0039 | 0.0444 | air |  |
| 37 | -2602.2407 | 0.9682 | 1.497 / 81.61 |  |
| 38 | -4.2205 | d38 | air |  |
| 39 | 14.3371 | 1.7539 | 1.43875 / 94.66 |  |
| 40 | -5.1856 | 0.2664 | 1.7859 / 44.20 |  |
| 41 | -7.6376 | d41 | air |  |
| 42 | 12.2267 | 1.8455 | 1.89286 / 20.36 |  |
| 43 | -112.8596 | 2.2179 | air |  |
| 44 | infinity | 5.5447 | 1.51633 / 64.14 | plane plate |
| 45 | infinity | 0.1109 | air |  |
| 46 | infinity | 0.6654 | 1.48749 / 70.24 | plane plate |
| 47 | infinity | 0.0319 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.863105946 | -8.48838562032E-03 | 3.58229624368E-02 | -9.326019605606E-03 | -7.016597535287E-04 | 6.964900036099E-04 | -5.874094212214E-05 | -2.405710895732E-05 | 4.765944077027E-06 | 2.868353689495E-07 | -1.436567001258E-07 | 4.63031883365E-09 | 2.099124645986E-09 | -1.843107609121E-10 | -1.263292218293E-11 | 2.101827885865E-12 | -1.258973565408E-14 | -8.457471044504E-15 | 3.302329024991E-16 |
| 2 | -0.68995325 | -3.143703130843E-03 | 2.075819200828E-02 | -1.074561605664E-03 | -2.265299557429E-03 | 4.382752692656E-04 | 6.896939929412E-05 | -2.227780250099E-05 | -1.466752831877E-06 | 7.560550132294E-07 | 4.660757172061E-09 | -1.502980442253E-08 | 2.604720237471E-10 | 2.058924022206E-10 | -8.041901173895E-12 | -1.551465998823E-12 | 8.071496668553E-14 | 5.73545234023E-15 | -3.661023978258E-16 |
| 17 | 0 | 5.853883428599E-04 | 1.39254258139E-03 | 1.033342238282E-03 | 2.294838764873E-04 | -5.070209985669E-04 | 1.754797954593E-05 | 1.284758570969E-04 | -2.606155130656E-05 | -1.357460347157E-05 | 3.779862991883E-06 | 9.034160226186E-07 | -2.926271292839E-07 | -3.917726629409E-08 | 1.362728190195E-08 | 1.004053293376E-09 | -3.581384042498E-10 | -1.124465182314E-11 | 4.027908776429E-12 |
| 18 | 0 | 1.600701924905E-03 | -6.271158107739E-04 | 7.375444379015E-03 | -5.305197362912E-03 | 1.392069370243E-03 | 7.4017524668E-04 | -6.975680042824E-04 | 1.093880102665E-04 | 8.898194943887E-05 | -3.946780471087E-05 | -1.240134031402E-06 | 3.751189331531E-06 | -5.175591468741E-07 | -1.288370093228E-07 | 3.629813154912E-08 | -2.956653551875E-11 | -7.251540709593E-10 | 5.851265644449E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 |
| f_2 | focal length | position 2 | 1.42 | mm | 0.00568 | printed | Table 1 |
| f_3 | focal length | position 3 | 1.8 | mm | 0.0072 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
