# Camera lens, 17 elements, 16.492 mm, f/2.88

- lens: US9746649B2/example-3
- source: US9746649B2
- example: Example 3, TABLE-US-00009 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.492
- f_number: 2.88
- half_field_deg: 44.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 17
elements and 6 aspheric surfaces. The focal length is 16.492 mm at f/2.88, with a half field of 44.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.44802 | 1.81 | 1.84661 / 23.88 | element 1 |
| 2 | 51.56054 | 6.024 | 1.618 / 63.33 | element 2 |
| 3 | 119.04201 | 0.1 | air |  |
| 4 | 55.79377 | 6.072 | 1.755 / 52.32 | element 3 |
| 5 | 205.02447 | 0.8 | air |  |
| 6 | 151.44478 | 2 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 13.37604 | 8.454 | air | asphere |
| 8 | -37.83715 | 1.01 | 1.6968 / 55.53 | element 5 |
| 9 | 17.12431 | 7.893 | 1.90366 / 31.31 | element 6 |
| 10 | -41.50609 | 1.205 | air |  |
| 11 | -23.85142 | 1 | 1.72916 / 54.68 | element 7 |
| 12 | -96.38918 | 20.165 | air |  |
| 13 | 30.53747 | 4 | 1.68893 / 31.16 | element 8, asphere |
| 14 | -577.09433 | 2 | air | asphere |
| 15 | infinity | 3.652 | air | stop |
| 16 | 30.4062 | 1.01 | 1.92286 / 18.9 | element 9 |
| 17 | 19.31761 | 6.246 | 1.497 / 81.54 | element 10 |
| 18 | -33.0005 | 0.5 | air |  |
| 19 | -422.28074 | 3.51 | 1.497 / 81.54 | element 11 |
| 20 | -23.67547 | 0.8 | 1.79952 / 42.22 | element 12 |
| 21 | 31.29122 | 1.671 | air |  |
| 22 | 19.74958 | 5.839 | 1.62087 / 63.88 | element 13, asphere |
| 23 | -26.27159 | 2 | air | asphere |
| 24 | -736.81576 | 0.8 | 1.618 / 63.33 | element 14 |
| 25 | 21.2942 | 2.235 | air |  |
| 26 | -364.08563 | 0.81 | 1.80518 / 25.42 | element 15 |
| 27 | 48.68916 | 2.582 | 1.497 / 81.54 | element 16 |
| 28 | -99.88406 | 2.558 | air |  |
| 29 | 220.56869 | 3 | 1.95906 / 17.47 | element 17 |
| 30 | -79.47003 | 19.687 | air |  |
| 31 | infinity | 2.15 | 1.54763 / 54.98 |  |
| 32 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 33 | infinity | 0.513 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -2.5262922E-05 | 4.4097795E-06 | -1.770008E-07 | -1.8337577E-08 | 1.7477965E-09 | 4.2100081E-11 | -7.9771762E-12 |
| 7 | -2.60742 | 7.2068095E-05 | 1.708336E-05 | -4.3563271E-06 | 6.5542961E-07 | -4.6860578E-08 | -1.6453238E-09 | 4.587556E-10 |
| 13 | 0 | 2.6877347E-06 | -8.6383638E-06 | 1.559852E-06 | -8.0520831E-08 | -7.4712923E-09 | 8.8374702E-10 | -9.2048146E-12 |
| 14 | 0 | 8.6544405E-06 | -6.3419377E-06 | 8.3378906E-07 | 1.1522855E-08 | -6.684988E-09 | -2.2795091E-10 | 6.2326332E-11 |
| 22 | 0 | -5.7314144E-05 | 5.6268422E-06 | -5.9376227E-07 | -5.0222306E-08 | 1.3105598E-08 | 6.0074452E-10 | -2.3312863E-10 |
| 23 | 0 | -5.2039171E-06 | 2.6858624E-06 | 6.0308104E-07 | -2.4897247E-07 | 2.0248278E-08 | 2.2021883E-09 | -3.8663923E-10 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 6 | -5.3236937E-14 | 2.2906373E-14 | 4.1770049E-17 | -4.4454593E-17 | 4.2736425E-19 | 1.9987097E-20 |
| 7 | -5.0240999E-12 | -2.0232118E-12 | 1.4469311E-14 | 5.0703031E-15 | 2.6938032E-16 | -2.1887624E-17 |
| 13 | -7.1357212E-13 | -1.7781736E-14 | 0 | 0 | 0 | 0 |
| 14 | 7.5748892E-14 | -1.5294111E-13 | 0 | 0 | 0 | 0 |
| 22 | -3.5379162E-12 | 2.3294931E-12 | 2.8795069E-14 | -1.4288029E-14 | -1.3394466E-16 | 4.0233296E-17 |
| 23 | -5.6426991E-12 | 2.9204281E-12 | 1.2247572E-14 | -1.0904473E-14 | -5.9016344E-16 | 5.7585817E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.492 | mm | 0.066 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
- A13-A16 are printed with only two values per block of three surfaces; they are assigned to
  surfaces 6, 7 and 22, 23, which a ray trace confirms.
