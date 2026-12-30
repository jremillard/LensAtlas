# Zoom lens, 10 elements, 2.87 to 9.88 mm, f/1.61 to 2.89

- lens: US8947786B2/example-3
- source: US8947786B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.87 to 9.88
- f_number: 1.61 to 2.89
- half_field_deg: 59.225 to 18.835
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 10 elements and 4 aspheric surfaces. The focal length is 2.87 to 9.88 mm
at f/1.61 to 2.89, with a half field of 59.225 to 18.835 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d11 | d19 |
|---|---|---|---|---|---|---|
| 1 | 2.87 | 1.61 | 59.225 | 22.68 | 9.52 | 5 |
| 2 | 6.37 | 2.06 | 28.795 | 3.92 | 5.28 | 9.24 |
| 3 | 9.88 | 2.89 | 18.835 | 1.49 | 1.04 | 13.48 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.51 | 4 | 1.7725 / 49.6 | element 1 |
| 2 | 14.8024 | 3.31 | air |  |
| 3 | 20.2555 | 4 | 1.72916 / 54.7 | element 2 |
| 4 | 9.7018 | 3.63 | air |  |
| 5 | 24.7134 | 0.9 | 1.72916 / 54.7 | element 3 |
| 6 | 8.1004 | 4.47 | air |  |
| 7 | -45.6852 | 1.92 | 2.03796 / 24.2 | element 4 |
| 8 | -17.9971 | 0.14 | air |  |
| 9 | -17.7204 | 2.13 | 1.66134 / 58.4 | element 5, asphere |
| 10 | -58.9721 | d10 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | 8.3708 | 2.61 | 1.56865 / 58.3 | element 6, asphere |
| 13 | 464.6324 | 0.1 | air | asphere |
| 14 | 26.944 | 0.8 | 1.76615 / 45.5 | element 7 |
| 15 | 7.4144 | 5.59 | 1.497 / 81.5 | element 8 |
| 16 | -10.2177 | 0.1 | air |  |
| 17 | 21.0849 | 0.87 | 1.84483 / 39.2 | element 9 |
| 18 | 5.8857 | 4 | 1.497 / 81.5 | element 10 |
| 19 | -558.9056 | d19 | air |  |
| 20 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 21 | infinity | 1.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 9 | -0.295489 | -1.2549E-04 | -1.36713E-04 | 5.64304E-07 | 8.00999E-06 | -1.07116E-06 | 1.41212E-09 | -1.72646E-09 |
| 10 | 52.0756 | -9.2265E-05 | -1.79172E-04 | 1.24964E-05 | 7.16013E-07 | -4.50657E-08 | -8.3148E-09 | -3.55383E-09 |
| 12 | 1.13233 | 1.85136E-04 | -3.7118E-04 | 5.91714E-05 | -5.71101E-06 | -3.23915E-06 | 1.92987E-07 | 3.19566E-07 |
| 13 | -378515 | 2.29414E-04 | 9.15071E-04 | -3.30492E-04 | 1.13061E-04 | -8.9209E-06 | -1.57598E-06 | -7.63497E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 9 | 4.21284E-10 | 1.95283E-10 | -1.34378E-12 | -4.24662E-13 | -2.04555E-13 | -1.38344E-13 | -8.10365E-15 |
| 10 | -2.3113E-10 | 2.12494E-11 | 6.5912E-12 | -1.04168E-12 | 2.37935E-13 | 1.2658E-14 | -7.66392E-15 |
| 12 | -5.83721E-08 | -6.92501E-09 | -5.29505E-10 | 7.12424E-10 | 3.16203E-11 | -1.02825E-11 | -3.83181E-12 |
| 13 | 8.53844E-08 | 1.19681E-08 | -3.20927E-09 | 1.71345E-10 | -1.2627E-10 | 6.72053E-12 | 3.52704E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 9 | 3.38197E-15 | 2.13816E-16 | 1.85399E-17 | -6.99641E-18 |
| 10 | 7.48268E-16 | -5.48901E-17 | -5.41483E-18 | 9.33221E-19 |
| 12 | -2.98609E-13 | 6.62196E-14 | 4.59294E-14 | -6.17031E-15 |
| 13 | 2.53314E-13 | -3.94164E-14 | -2.2623E-14 | 2.559E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.87 | mm | 0.0115 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 6.37 | mm | 0.0255 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 9.88 | mm | 0.0395 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
