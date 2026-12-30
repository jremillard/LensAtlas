# Zoom lens, 17 elements, 18.54 to 33.95 mm, f/2.83

- lens: US10379319B2/example-3
- source: US10379319B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.54 to 33.95
- f_number: 2.83
- half_field_deg: 49.9 to 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
manufacturing zoom lens". It has 17 elements and 7 aspheric surfaces. The focal length is 18.54 to
33.95 mm at f/2.83, with a half field of 49.9 to 31.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d17 | d22 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.54 | 2.83 | 49.9 | 22.618 | 3.5 | 4.734 | 5.273 | 18.156766 |
| 2 | 25.21 | 2.83 | 40.1 | 9.438 | 5.288 | 2.946 | 15.525 | 18.236682 |
| 3 | 33.95 | 2.83 | 31.7 | 0.5 | 6.734 | 1.5 | 29.215 | 18.358618 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.13853 | 2 | 1.8208 / 42.7 | element 1, asphere |
| 2 | 20.52237 | 7.45 | air | asphere |
| 3 | 42.79628 | 2 | 1.843 / 37.4 | element 2 |
| 4 | 23.01367 | 14.005 | air |  |
| 5 | -42.12649 | 2 | 1.49782 / 82.6 | element 3 |
| 6 | 60.80104 | 0.15 | air |  |
| 7 | 55.48158 | 6.486 | 2.001 / 29.1 | element 4 |
| 8 | -197.93506 | d8 | air |  |
| 9 | 46.12318 | 12.702 | 1.58313 / 59.4 | element 5, asphere |
| 10 | -26.66064 | 1.5 | 1.61772 / 49.8 | element 6 |
| 11 | -71.59323 | 0.15 | air |  |
| 12 | 68.7253 | 1.5 | 1.51742 / 52.2 | element 7 |
| 13 | 35.19343 | 8.395 | air |  |
| 14 | 27.39712 | 1.5 | 1.84666 / 23.8 | element 8 |
| 15 | 20.26274 | 11.974 | 1.48749 / 70.3 | element 9 |
| 16 | -34.96195 | 1.5 | 1.8 / 25.6 | element 10 |
| 17 | -55.58525 | d17 | air |  |
| 18 | infinity | 4 | air |  |
| 19 | -144.55027 | 1.5 | 1.744 / 44.8 | element 11 |
| 20 | 20.23731 | 4.012 | 1.80244 / 25.6 | element 12 |
| 21 | 40.54944 | 1 | air | asphere |
| 22 | infinity | d22 | air |  |
| 23 | 29.62933 | 6.997 | 1.49782 / 82.6 | element 13 |
| 24 | -75.50908 | 1.5 | 1.88202 / 37.2 | element 14 |
| 25 | -112.41227 | 0.15 | air | asphere |
| 26 | 34.10106 | 1.5 | 1.90043 / 37.4 | element 15 |
| 27 | 19.08383 | 7.811 | 1.49782 / 82.6 | element 16 |
| 28 | 56.0339 | d28 | air |  |
| 29 | -135 | 4.569 | 1.7725 / 49.5 | element 17, asphere |
| 30 | -51.50452 | d30 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.9719 | -3.80899E-06 | 3.65826E-09 | -2.38771E-12 | 7.43869E-16 |
| 2 | -0.9118 | -1.21936E-06 | 2.60285E-09 | 9.42881E-13 | 3.2223E-15 |
| 9 | 0 | -3.25645E-06 | 5.35394E-10 | 0 | 0 |
| 21 | -0.5403 | -1.02727E-06 | -1.01707E-08 | 9.24484E-11 | -2.4057E-13 |
| 25 | 0 | 9.28617E-06 | 1.98222E-09 | 3.47233E-11 | -1.62414E-13 |
| 29 | 0 | 8.29178E-06 | -3.50865E-08 | 1.26307E-10 | -1.6007E-13 |
| 30 | 0 | 1.30379E-05 | -4.40208E-08 | 1.33306E-10 | -1.56261E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.54 | mm | 0.0742 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.069 | mm | 0.0723 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 25.21 | mm | 0.101 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 18.074 | mm | 0.0723 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 33.95 | mm | 0.136 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 18.064 | mm | 0.0723 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 18.1568),
  `bf_2` (calculated 18.2367), `bf_3` (calculated 18.3586). The patent means something else, or the
  number was misread.
