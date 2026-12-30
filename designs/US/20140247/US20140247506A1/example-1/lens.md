# Camera lens, 10 elements, 61.06 mm, f/2.48

- lens: US20140247506A1/example-1
- source: US20140247506A1
- example: Example 1 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 61.06
- f_number: 2.48
- half_field_deg: 12.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "MEDIUM TELEPHOTO LENS AND IMAGING DEVICE". It
has 10 elements and 2 aspheric surfaces. The focal length is 61.06 mm at f/2.48, with a half field
of 12.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.9744 | 3.17 | 1.48749 / 70.2 | element 1 |
| 2 | infinity | 0.1 | air |  |
| 3 | 28.9998 | 3.8 | 1.58913 / 61.1 | element 2 |
| 4 | 52.7228 | 0.1 | air |  |
| 5 | 18.5122 | 5.5 | 1.72916 / 54.7 | element 3 |
| 6 | 57.135 | 1.16 | 1.6668 / 33.1 | element 4 |
| 7 | 12.7943 | 4.2 | air |  |
| 8 | infinity | 2.6 | air | stop |
| 9 | -317.3207 | 1.01 | 1.51742 / 48.8 | element 5 |
| 10 | 17.18 | 2.8 | 1.497 / 81.5 | element 6 |
| 11 | 52.4398 | 2.54 | air |  |
| 12 | 34.5881 | 2.6 | 1.80348 / 40.4 | element 7, asphere |
| 13 | 106.5522 | 1.8 | air | asphere |
| 14 | infinity | 1.8 | 1.72916 / 54.7 | element 8 |
| 15 | 22.466 | 3.55 | air |  |
| 16 | 28.6691 | 2.82 | 1.51823 / 58.9 | element 9 |
| 17 | 77.4943 | 1.81 | air |  |
| 18 | 236.5466 | 3 | 1.804 / 46.6 | element 10 |
| 19 | -56.9828 | 18.46 | air |  |
| 20 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 21 | infinity | -0.001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 12 | -31.54014 | -1.88631E-04 | 2.861281E-04 | -7.19871E-05 | 1.134194E-05 | -2.726246E-07 | -1.992572E-07 | 2.806654E-08 |
| 13 | 60.1 | -1.680437E-04 | 1.554805E-04 | -5.548409E-05 | 1.067906E-05 | -1.051099E-06 | 4.143267E-08 | 3.478004E-10 |

| surface | A10 |
|---|---|
| 12 | -1.18193E-09 |
| 13 | -4.029777E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 61.06 | mm | 0.244 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20140247506_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d13 = 1.8, 10.57, 23.73; d19 = 0.0001554805, 0.00005548409, 0.00001067906.
- Corrected on 2026-12-30: the Abbe number of surface 6 is 33.1, not 31.1. The patent prints 31.1.
  Of 146 patents in LensAtlas with this index, 144 print an Abbe number within 0.25 of 33.1. The
  focus for blue and red light (486 and 656 nm) then differs by 0.09 % of the focal length instead
  of 0.14 %.
