# Projection zoom lens with an image inside, 23 elements, 1 to 1.8 mm, f/2 to 2.74

- lens: US10788654B2/example-2
- source: US10788654B2
- example: Example 2, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.8
- f_number: 2 to 2.74
- half_field_deg: 68.7 to 55.2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 23 elements with 4 aspheric surfaces. The
focal length is 1 to 1.8 mm at f/2 to 2.74, with a half field of 68.7 to 55.2 degrees. The table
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

| position | focal length | F-number | half field (deg) | d18 | d20 | d28 | d30 | d38 | d41 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 68.7 | 11.18 | 3.33 | 9.01 | 0.11 | 2.77 | 1.44 | 115.3274 |
| 2 | 1.42 | 2.35 | 61.3 | 11.22 | 3.2 | 4.27 | 2.09 | 1.63 | 5.43 | 115.3274 |
| 3 | 1.8 | 2.74 | 55.2 | 11.38 | 3.65 | 1.27 | 2.7 | 0.11 | 8.74 | 115.3274 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.4278 | 0.9049 | 1.53158 / 55.08 | asphere |
| 2 | -5.7024 | 0.8791 | air | asphere |
| 3 | 15.6682 | 0.2994 | 1.804 / 46.58 |  |
| 4 | 3.9734 | 2.1551 | air |  |
| 5 | -62.1949 | 0.2994 | 1.62299 / 58.16 |  |
| 6 | 4.9028 | 1.1637 | air |  |
| 7 | -23.6297 | 2.2176 | 1.80518 / 25.42 |  |
| 8 | -9.1027 | 6.6826 | air |  |
| 9 | -24.8406 | 0.987 | 1.80809 / 22.76 |  |
| 10 | -7.9452 | 0.1505 | air |  |
| 11 | 13.1756 | 2.6612 | 1.43875 / 94.66 |  |
| 12 | -6.0256 | 0.2462 | 1.59551 / 39.24 |  |
| 13 | -10.4214 | 0.1696 | air |  |
| 14 | 37.1061 | 0.2439 | 1.84666 / 23.78 |  |
| 15 | 5.1644 | 2.8639 | 1.497 / 81.61 |  |
| 16 | -10.0525 | 0.8511 | air |  |
| 17 | -5.9112 | 0.8476 | 1.51007 / 56.24 | asphere |
| 18 | -4.5646 | d18 | air | asphere |
| 19 | 8.5299 | 3.482 | 1.804 / 46.58 |  |
| 20 | 15.2478 | d20 | air |  |
| 21 | -12.6763 | 0.3549 | 1.56732 / 42.82 |  |
| 22 | 10.7676 | 2.0605 | air |  |
| 23 | -19.9811 | 2.0944 | 1.6668 / 33.05 |  |
| 24 | -7.3928 | 0.0444 | air |  |
| 25 | 7.7933 | 2.8233 | 1.79952 / 42.22 |  |
| 26 | 60.5292 | 0.3865 | air |  |
| 27 | -95.9014 | 0.3327 | 1.60311 / 60.64 |  |
| 28 | 7.1833 | d28 | air |  |
| 29 | 26.7269 | 0.6715 | 1.788 / 47.37 |  |
| 30 | -27.9794 | d30 | air |  |
| 31 | 5.582 | 1.1575 | 1.804 / 46.58 |  |
| 32 | -14.8685 | 0.2241 | 1.6398 / 34.47 |  |
| 33 | 4.041 | 2.2483 | air |  |
| 34 | infinity | 0.6653 | air | stop |
| 35 | -3.8473 | 0.2218 | 1.85478 / 24.80 |  |
| 36 | -40.4076 | 0.0444 | air |  |
| 37 | 222.608 | 0.9786 | 1.497 / 81.61 |  |
| 38 | -4.2341 | d38 | air |  |
| 39 | 13.7253 | 1.7116 | 1.43875 / 94.66 |  |
| 40 | -5.1881 | 0.5422 | 1.7859 / 44.20 |  |
| 41 | -7.812 | d41 | air |  |
| 42 | 12.0137 | 1.6542 | 1.89286 / 20.36 |  |
| 43 | -142.0376 | 2.2178 | air |  |
| 44 | infinity | 5.5446 | 1.51633 / 64.14 | plane plate |
| 45 | infinity | 0.1109 | air |  |
| 46 | infinity | 0.6654 | 1.48749 / 70.24 | plane plate |
| 47 | infinity | 0.0318 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.86521546 | -8.401433460758E-03 | 3.63579480445E-02 | -9.505334738592E-03 | -7.191126513198E-04 | 7.142469940398E-04 | -6.020044597994E-05 | -2.483508221274E-05 | 4.923005900237E-06 | 2.986980886603E-07 | -1.49389049474E-07 | 4.809839275446E-09 | 2.197188222084E-09 | -1.933253237137E-10 | -1.33099782525E-11 | 2.220043725002E-12 | -1.333062435438E-14 | -8.992681869239E-15 | 3.523284749764E-16 |
| 2 | -0.686099814 | -3.003098334035E-03 | 2.105318578887E-02 | -1.107736187289E-03 | -2.295593060806E-03 | 4.407987954941E-04 | 7.121121593496E-05 | -2.247319306588E-05 | -1.556881829174E-06 | 7.638000071253E-07 | 6.956781218721E-09 | -1.521886940299E-08 | 2.25674059027E-10 | 2.082276502129E-10 | -7.69539351776E-12 | -1.566487868514E-12 | 7.869820554035E-14 | 5.759935199069E-15 | -3.595094893134E-16 |
| 17 | 0 | 6.482820386726E-04 | 8.151594834961E-04 | 1.350161903432E-03 | 2.488102341535E-04 | -6.315085715986E-04 | 3.69170359197E-05 | 1.542927183606E-04 | -3.300924717795E-05 | -1.637554434555E-05 | 4.747771030448E-06 | 1.088611133476E-06 | -3.676645934796E-07 | -4.685736959315E-08 | 1.707098764412E-08 | 1.191839334383E-09 | -4.465599402503E-10 | -1.331286164559E-11 | 5.007243319333E-12 |
| 18 | 0 | 1.863528890342E-03 | -1.387023226099E-03 | 7.738958092922E-03 | -5.220445065354E-03 | 1.214535639146E-03 | 7.70732845295E-04 | -6.673798610487E-04 | 9.897235964114E-05 | 8.657934625022E-05 | -3.807239128195E-05 | -1.19345768065E-06 | 3.653378278016E-06 | -5.110166290618E-07 | -1.254452469622E-07 | 3.582200891663E-08 | -6.556047307629E-11 | -7.154609866379E-10 | 5.80678658775E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 5 |
| f_2 | focal length | position 2 | 1.42 | mm | 0.00568 | printed | Table 5 |
| f_3 | focal length | position 3 | 1.8 | mm | 0.0072 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
