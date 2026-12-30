# Zoom lens, 16 elements, 14.4 to 23.3 mm, f/2.91

- lens: US12000998B2/example-6
- source: US12000998B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 14.4 to 23.3
- f_number: 2.91
- half_field_deg: 57.371 to 42.2585
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Magnification-variable optical system, optical
apparatus, and method for manufacturing magnification-variable optical system". It has 16 elements
and 4 aspheric surfaces. The focal length is 14.4 to 23.3 mm at f/2.91, with a half field of 57.371
to 42.2585 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d12 | d15 | d22 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.4 | 2.91 | 57.371 | 20.6874 | 6.6363 | 1.5 | 5.7449 | 0.5 |
| 2 | 18 | 2.91 | 50.2965 | 10.5726 | 9.9733 | 3.6282 | 2.4116 | 5.5629 |
| 3 | 20 | 2.91 | 46.919 | 6.5831 | 10.6667 | 4.945 | 1.2488 | 8.4375 |
| 4 | 23.3 | 2.91 | 42.2585 | 1.5 | 10.4559 | 6.2785 | 0 | 13.695 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 201.4901 | 3.1 | 1.5168 / 64.13 | element 1, asphere |
| 2 | 15.2473 | 15.4015 | air | asphere |
| 3 | 603.8279 | 2 | 1.795256 / 45.25 | element 2 |
| 4 | 42.2007 | 8.235 | air | asphere |
| 5 | -63.7303 | 1.7 | 1.49782 / 82.57 | element 3 |
| 6 | 37.4616 | 0.2008 | air |  |
| 7 | 34.7568 | 5.6708 | 1.883 / 40.66 | element 4 |
| 8 | infinity | d8 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | 44.7965 | 1.1 | 1.963 / 24.11 | element 5 |
| 11 | 20.5527 | 4.6 | 1.69895 / 30.13 | element 6 |
| 12 | -190.9319 | d12 | air |  |
| 13 | 49.0558 | 1.1 | 1.963 / 24.11 | element 7 |
| 14 | 29.9609 | 5.8 | 1.5168 / 64.13 | element 8 |
| 15 | -38.9734 | d15 | air |  |
| 16 | infinity | 2.7 | air | stop |
| 17 | -51.6576 | 1.1 | 1.883 / 40.66 | element 9 |
| 18 | -116.3501 | 1.3131 | air |  |
| 19 | -38.6822 | 1.1 | 1.883 / 40.66 | element 10 |
| 20 | 25.7541 | 3.9 | 1.963 / 24.11 | element 11 |
| 21 | -180.39 | 1.2 | air |  |
| 22 | infinity | d22 | air |  |
| 23 | 31.7152 | 8.6 | 1.49782 / 82.57 | element 12 |
| 24 | -21.9588 | 1.2 | 1.83481 / 42.73 | element 13 |
| 25 | -35.9397 | 0.2 | air |  |
| 26 | 64.5388 | 1.2 | 1.90265 / 35.72 | element 14 |
| 27 | 23.4943 | 10 | 1.49782 / 82.57 | element 15 |
| 28 | -24.5354 | 0.2 | air |  |
| 29 | -29.069 | 1.2 | 1.860999 / 37.1 | element 16 |
| 30 | -47.9865 | d30 | air | asphere |
| 31 | infinity | 35.2 | air |  |
| 32 | infinity | 2 | 1.5168 / 64.13 |  |
| 33 | infinity | 1.0502 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 5.05392E-06 | -4.62096E-09 | 4.79306E-12 | -2.73669E-15 | 8.6672E-19 |
| 2 | -1 | 3.76598E-06 | 8.88285E-09 | -7.50984E-12 | -1.78288E-14 | -8.3771E-17 |
| 4 | 1 | 1.41674E-05 | 2.34561E-09 | 1.37528E-10 | -4.20057E-13 | 1.0803E-15 |
| 30 | 0 | 9.98516E-06 | 4.68513E-09 | 1.00957E-10 | -3.98485E-13 | 9.8755E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4 | mm | 0.0576 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 20 | mm | 0.08 | printed | lens table of Example 6 in text.md |
| f_4 | focal length | position 4 | 23.3 | mm | 0.0932 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
