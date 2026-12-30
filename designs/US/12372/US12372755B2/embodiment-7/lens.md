# Miniature camera lens, 5 elements, 1.66 mm, f/1.8

- lens: US12372755B2/embodiment-7
- source: US12372755B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.66
- f_number: 1.8
- half_field_deg: 43.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Optical lens assembly and
photographing module". It has 5 elements and 10 aspheric surfaces. The focal length is 1.66 mm at
f/1.8, with a half field of 43.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.08 | air | stop |
| 2 | 1.024 | 0.3 | 1.54 / 56 | element 1, asphere |
| 3 | 3.342 | 0.12 | air | asphere |
| 4 | 2.714 | 0.18 | 1.67 / 19.24 | element 2, asphere |
| 5 | 1.536 | 0.07 | air | asphere |
| 6 | 4.233 | 0.28 | 1.54 / 56 | element 3, asphere |
| 7 | 11.737 | 0.09 | air | asphere |
| 8 | -10.029 | 0.38 | 1.54 / 56 | element 4, asphere |
| 9 | -0.465 | 0.03 | air | asphere |
| 10 | 1.668 | 0.25 | 1.54 / 56 | element 5, asphere |
| 11 | 0.365 | 0.39 | air | asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 |  |
| 13 | infinity | 0.14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.0202 | -6.9929E-02 | 2.057E+00 | -3.2573E+01 | 2.2234E+02 | -8.0466E+02 | 1.0676E+03 | 0 |
| 3 | -99.8 | -3.8921E-01 | -1.6483E+00 | -2.7927E+00 | 1.9078E+01 | -8.8366E+01 | 2.2753E+02 | 0 |
| 4 | -99.8 | -6.153E-01 | -4.8916E+00 | 3.2016E+01 | -2.1758E+02 | 8.4326E+02 | -1.0614E+03 | 0 |
| 5 | -36.249 | 5.3147E-01 | -7.1678E+00 | 4.0431E+01 | -1.3785E+02 | 2.5239E+02 | -1.9661E+02 | 0 |
| 6 | 2.1597 | -3.8419E-01 | 3.1218E+00 | 1.8855E+02 | 1.8855E+02 | -5.3342E+02 | 5.4939E+02 | 0 |
| 7 | -39.329 | -8.6067E-01 | 5.5064E+00 | -3.0504E+01 | 2.5331E+01 | 2.0287E+02 | -6.686E+02 | 6.7615E+02 |
| 8 | 99.8 | -5.1032E-01 | 7.7365E+00 | -5.1551E+01 | 1.9699E+02 | -5.1184E+02 | 7.725E+02 | -4.8191E+02 |
| 9 | -3.692 | -5.1287E-01 | 2.1969E+00 | -6.0975E+00 | 2.3092E+01 | -4.5086E+01 | 3.9103E+01 | -1.2601E+01 |
| 10 | -99.8 | -6.4876E-01 | -1.2877E+00 | 6.0313E+00 | -8.0543E+00 | 5.2722E+00 | -1.7395E+00 | 2.3175E-01 |
| 11 | -4.3716 | -7.5154E-01 | 1.3745E+00 | -1.8754E+00 | 1.7454E+00 | -1.047E+00 | 3.5658E-01 | -5.0863E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.66 | mm | 0.00664 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.67258). The
  patent means something else, or the number was misread.
- A8 of surface 6: the text prints the same number for A8 and A10 (188.55), so A8 is a misprint. It
  stays as printed. With about -33.0 real rays reach one focus over the full aperture; with the
  printed number they miss it by up to a few tenths of a millimeter and more.
