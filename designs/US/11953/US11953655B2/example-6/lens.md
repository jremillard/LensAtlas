# Miniature camera lens, 7 elements, 4.15 mm, f/1.29

- lens: US11953655B2/example-6
- source: US11953655B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.15
- f_number: 1.29
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 4.15 mm at f/1.29, with a half field
of 40.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.6046 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.3748 | 0.746 | 1.81 / 46.6 | element 1, asphere |
| 2 | 7.6745 | 0.04 | air | asphere |
| 3 | 3.3903 | 0.24 | 1.67 / 20.4 | element 2, asphere |
| 4 | 1.7461 | 0.1847 | air | asphere |
| 5 | 4.0685 | 0.507 | 1.55 / 56.1 | element 3, asphere |
| 6 | 30.1448 | 0.3709 | air | asphere |
| 7 | 180.0662 | 0.3859 | 1.55 / 56.1 | element 4, asphere |
| 8 | 154.4671 | 0.205 | air | asphere |
| 9 | -400 | 0.25 | 1.67 / 20.4 | element 5, asphere |
| 10 | 10.9997 | 0.2256 | air | asphere |
| 11 | 3.8667 | 0.5958 | 1.55 / 56.1 | element 6, asphere |
| 12 | -2.7902 | 0.3692 | air | asphere |
| 13 | -5.6659 | 0.3169 | 1.54 / 55.8 | element 7, asphere |
| 14 | 2.2415 | 0.368 | air | asphere |
| 15 | infinity | 0.11 | 1.52 / 64.2 |  |
| 16 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0581 | -0.0043053 | 0.012721 | -0.032213 | 0.047849 | -0.043885 | 0.024954 | -0.008595 |
| 2 | -1.0416 | -0.034072 | 0.17869 | -0.33711 | 0.381 | -0.27739 | 0.12938 | -0.036699 |
| 3 | 0.4118 | -0.12974 | 0.37301 | -0.67786 | 0.7709 | -0.57926 | 0.28428 | -0.086604 |
| 4 | 0.0449 | -0.1088 | 0.18774 | -0.28227 | 0.25344 | -0.13264 | 0.028498 | 0.0058527 |
| 5 | 1.0135 | -0.006001 | 0.050026 | -0.045896 | 0.029929 | 0.016735 | -0.039655 | 0.028341 |
| 6 | 25 | -0.0025466 | -0.060341 | 0.28644 | -0.69604 | 1.0823 | -1.0507 | 0.62252 |
| 7 | -100 | -0.061196 | -0.059983 | 0.1456 | -0.35426 | 0.57086 | -0.60398 | 0.39926 |
| 8 | -44.4561 | -0.02257 | -0.22841 | 0.51436 | -0.78774 | 0.71369 | -0.3875 | 0.12709 |
| 9 | -80.4026 | 0.020443 | -0.44474 | 1.0463 | -1.3273 | 0.95304 | -0.38939 | 0.085527 |
| 10 | -55.6175 | 0.03434 | -0.63017 | 1.2588 | -1.34 | 0.86358 | -0.34621 | 0.084355 |
| 11 | -33.8418 | 0.22861 | -0.62447 | 0.78815 | -0.62374 | 0.328 | -0.1151 | 0.025473 |
| 12 | -11.4835 | 0.16067 | -0.18801 | 0.039791 | 0.065303 | -0.05726 | 0.020967 | -0.0040578 |
| 13 | -100 | -0.087896 | -0.11041 | 0.13014 | -0.059094 | 0.015356 | -0.0024754 | 2.457E-04 |
| 14 | -0.5335 | -0.20054 | 0.075709 | -0.013838 | -0.0017509 | 0.0015661 | -3.7887E-04 | 4.6968E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0.0016476 | -1.358E-04 |
| 2 | 0.0055851 | -3.3087E-04 |
| 3 | 0.014609 | -0.0010143 |
| 4 | -0.0051396 | 0.0010313 |
| 5 | -0.010089 | 0.0015464 |
| 6 | -0.20407 | 0.028519 |
| 7 | -0.14773 | 0.023165 |
| 8 | -0.024163 | 0.0021393 |
| 9 | -0.0084382 | 1.838E-04 |
| 10 | -0.011426 | 6.5911E-04 |
| 11 | -0.0031572 | 1.6518E-04 |
| 12 | 4.0745E-04 | -1.6764E-05 |
| 13 | -1.3798E-05 | 3.36E-07 |
| 14 | -2.9992E-06 | 7.782E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.15 | mm | 0.0166 | printed | lens table of Example 6 in text.md |
| f_element1 | focal length of element 1 in air |  | 4 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_element7 | focal length of element 7 in air |  | -2.94 | mm | 0.0235 | printed | lens table of Example 6 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.73 | mm | 0.0458 | printed | lens table of Example 6 in text.md |
| f_element3 | focal length of element 3 in air |  | 8.55 | mm | 0.0684 | printed | lens table of Example 6 in text.md |
| f_element4 | focal length of element 4 in air |  | -1999.67 | mm | 16 | printed | lens table of Example 6 in text.md |
| f_element5 | focal length of element 5 in air |  | -16.03 | mm | 0.128 | printed | lens table of Example 6 in text.md |
| f_element6 | focal length of element 6 in air |  | 3.07 | mm | 0.0246 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 4.12251),
  `f_element6` (calculated 3.04339). The patent means something else, or the number was misread.
- K is used as printed. The formula of the patent has (1 + K), so it is the usual conic constant.
