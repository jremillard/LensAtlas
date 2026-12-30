# Camera lens, 14 elements, 19.4 mm, f/1.85

- lens: US12578562B2/example-7
- source: US12578562B2
- example: Example 7, in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 19.4
- f_number: 1.85
- half_field_deg: 48.151
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 14 elements and 3 aspheric surfaces. The focal length is
19.4 mm at f/1.85, with a half field of 48.15 degrees. The table gives it focused at infinity and at
one near distance, to a magnification of -0.18.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.151 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d7 | d9 | d22 | d24 | d26 |
|---|---|---|---|---|---|---|
| 1 | infinity | 2.58845 | 6.71651 | 4.79891 | 8.88903 | 16.779 |
| 2 | 81.6108 | 7.34608 | 2 | 3.06288 | 10.60081 | 17.007171 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.2605 | 2.2 | 1.58144 / 40.98 | element 1 |
| 2 | 21.5 | 8.863 | air |  |
| 3 | 40 | 1.6 | 1.5168 / 64.13 | element 2 |
| 4 | 16.3297 | 13.845 | air | asphere |
| 5 | 226.386 | 1.6 | 1.49782 / 82.57 | element 3 |
| 6 | 25.1535 | 4.115 | 1.963 / 24.11 | element 4 |
| 7 | 37.0353 | d7 | air |  |
| 8 | 44.7152 | 3.9 | 1.801 / 34.92 | element 5 |
| 9 | -507.7065 | d9 | air |  |
| 10 | 97.7677 | 1.1 | 1.84666 / 23.8 | element 6 |
| 11 | 23.9065 | 4 | 1.95375 / 32.33 | element 7 |
| 12 | 255.948 | 5.9 | air |  |
| 13 | infinity | 3.637 | air | stop |
| 14 | -35.4276 | 1.1 | 1.7552 / 27.57 | element 8 |
| 15 | 62.9864 | 0.2 | air |  |
| 16 | 27.4558 | 6.8 | 1.49782 / 82.57 | element 9 |
| 17 | -34.3996 | 0.2 | air |  |
| 18 | 29.842 | 8.1 | 1.49782 / 82.57 | element 10 |
| 19 | -20.5482 | 1.2 | 1.95375 / 32.33 | element 11 |
| 20 | -144.8437 | 0.2 | air |  |
| 21 | 46.4167 | 4.3 | 1.963 / 24.11 | element 12 |
| 22 | -94.0236 | d22 | air |  |
| 23 | -66.0204 | 1.4 | 1.861 / 37.1 | element 13 |
| 24 | -222.4288 | d24 | air | asphere |
| 25 | -21.6485 | 1.4 | 1.861 / 37.1 | element 14 |
| 26 | -24.3902 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1 | 5.46124E-06 | 3.96542E-09 | -5.72094E-11 | 1.49065E-13 |
| 24 | -1 | 1.34226E-05 | -4.35028E-08 | -3.12005E-12 | 3.60919E-13 |
| 26 | -1 | 2.6994E-05 | 5.44918E-08 | 3.79479E-10 | -1.01631E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.39989 | mm | 0.0776 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.779 | mm | 0.0671 | printed | lens table of Example 7 in text.md |
| magnification_2 | magnification | position 2 | -0.17797 |  | 0.0018 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 7, 9, 22, 24 of the patent change with the object distance. The table
  gives all printed settings.
- The image distance of the near setting is not printed. It was calculated from the object distance,
  and the printed magnification then follows.
