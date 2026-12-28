# Zoom lens, 27 elements, 103.005 to 388.028 mm, f/4.12 to 6.49

- lens: US20180284478A1/example-1
- source: US20180284478A1
- example: Example 1 in text.md
- type: zoom lens
- elements: 27
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103.005 to 388.028
- f_number: 4.12 to 6.49
- half_field_deg: 5.89 to 1.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens from the patent "ZOOM LENS SYSTEM, IMAGING APPARATUS, AND CAMERA". It has 27 elements
and 2 aspheric surfaces. The focal length is 103.005 to 388.028 mm at f/4.12 to 6.49, with a half
field of 5.89 to 1.58 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d19 | d35 | d37 | d41 | d43 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 103.0054 | 4.12033 | 5.888 | 1 | 19.4767 | 17.5845 | 22.1439 | 11.7 | 1.09447 |
| 2 | 199.9222 | 5.17059 | 3.0455 | 49 | 14.3942 | 10.9731 | 21.3971 | 24.1407 | 0.97213 |
| 3 | 388.0283 | 6.49059 | 1.5774 | 76.6317 | 3.8806 | 2 | 20 | 45.0246 | 1.05519 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.0616 | 2.2 | 1.8061 / 33.3 | element 1 |
| 2 | 67.502 | 0.5 | air |  |
| 3 | 67.1971 | 8.23 | 1.497 / 81.6 | element 2 |
| 4 | 894.4175 | 0.2 | air |  |
| 5 | 187.1693 | 3.6043 | 1.437 / 95 | element 3 |
| 6 | 10935.1513 | d6 | air |  |
| 7 | 66.6848 | 3.7416 | 1.78472 / 25.7 | element 4 |
| 8 | -239.6911 | 0.01 | 1.56732 / 42.8 | element 5 |
| 9 | -239.6911 | 1.3 | 1.54814 / 45.8 | element 6 |
| 10 | 53.0134 | 19.184 | air |  |
| 11 | infinity | 1.8 | air | stop |
| 12 | -269.0192 | 0.8 | 1.84666 / 23.8 | element 7 |
| 13 | 49.4185 | 0.01 | 1.56732 / 42.8 | element 8 |
| 14 | 49.4185 | 2.2056 | 1.51742 / 52.1 | element 9 |
| 15 | 817.6637 | 2.969 | air |  |
| 16 | -45.5655 | 1.7535 | 1.8061 / 33.3 | element 10 |
| 17 | -29.4118 | 0.01 | 1.56732 / 42.8 | element 11 |
| 18 | -29.4118 | 0.8 | 1.51823 / 59 | element 12 |
| 19 | 82.2355 | d19 | air |  |
| 20 | 37.0822 | 5.0273 | 1.497 / 81.6 | element 13 |
| 21 | -47.1614 | 0.4 | air |  |
| 22 | 61.0564 | 4.758 | 1.56732 / 42.8 | element 14 |
| 23 | -30.549 | 0.01 | 1.56732 / 42.8 | element 15 |
| 24 | -30.549 | 0.8 | 1.90366 / 31.3 | element 16 |
| 25 | 1854.0849 | 2 | air |  |
| 26 | -55.9984 | 0.8 | 1.83481 / 42.7 | element 17 |
| 27 | 21.467 | 0.01 | 1.56732 / 42.8 | element 18 |
| 28 | 21.467 | 5.0902 | 1.69895 / 30 | element 19 |
| 29 | -121.9845 | 23.1416 | air |  |
| 30 | 151.9625 | 4.3715 | 1.51742 / 52.1 | element 20 |
| 31 | -30.7129 | 0.2 | air |  |
| 32 | 48.5219 | 4.9539 | 1.51823 / 59 | element 21 |
| 33 | -30.6232 | 0.01 | 1.56732 / 42.8 | element 22 |
| 34 | -30.6232 | 0.8 | 1.90366 / 31.3 | element 23 |
| 35 | -172.1256 | d35 | air |  |
| 36 | 63.9012 | 0.8 | 1.4971 / 81.6 | element 24, asphere |
| 37 | 18.3641 | d37 | air | asphere |
| 38 | -46.4624 | 0.8 | 1.618 / 63.4 | element 25 |
| 39 | 18.7815 | 0.01 | 1.56732 / 42.8 | element 26 |
| 40 | 18.7815 | 3.5948 | 1.6727 / 32.2 | element 27 |
| 41 | 1456.4843 | d41 | air |  |
| 42 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 43 | infinity | d43 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 36 | 0 | -8.12688E-06 | 1.14467E-07 | 7.22357E-10 | -1.59277E-11 |
| 37 | 0 | -1.07383E-05 | 8.3178E-08 | 1.93598E-09 | -2.9651E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103.0054 | mm | 0.412 | printed | the lens table of Example 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.09447 | mm | 0.0515 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 199.9222 | mm | 0.8 | printed | the lens table of Example 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.97213 | mm | 0.1 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 388.0283 | mm | 1.55 | printed | the lens table of Example 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.05519 | mm | 0.194 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20180284478_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
