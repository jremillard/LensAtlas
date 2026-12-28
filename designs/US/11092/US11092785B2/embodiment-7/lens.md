# Miniature camera lens, 5 elements, 3.63 mm, f/2.1

- lens: US11092785B2/embodiment-7
- source: US11092785B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.63
- f_number: 2.1
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly
comprising five lenses of +−−+−, +−0+−, +−++−, +−+−−, or +−−−− refractive powers, image capturing
unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.63 mm
at f/2.1, with a half field of 41.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.303 | air | stop |
| 2 | 1.314 | 0.577 | 1.545 / 56.1 | element 1, asphere |
| 3 | 6.398 | 0.084 | air | asphere |
| 4 | 126.905 | 0.23 | 1.669 / 19.5 | element 2, asphere |
| 5 | 5.123 | 0.163 | air | asphere |
| 6 | infinity | 0.155 | air |  |
| 7 | -15.285 | 0.37 | 1.566 / 37.4 | element 3, asphere |
| 8 | -11.381 | 0.435 | air | asphere |
| 9 | 3.689 | 0.359 | 1.566 / 37.4 | element 4, asphere |
| 10 | 6.11 | 0.296 | air | asphere |
| 11 | 3.062 | 0.662 | 1.534 / 55.9 | element 5, asphere |
| 12 | 1.407 | 0.4 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.11799 | -2.1887E-02 | 2.5182E-02 | -7.2359E-03 | -4.236E-01 | 9.8687E-01 | -1.0002E+00 | 3.1665E-01 |
| 3 | 8.2163 | -1.1608E-01 | -2.2205E-01 | 1.6978E+00 | -5.3032E+00 | 8.8423E+00 | -7.8043E+00 | 2.7928E+00 |
| 4 | -99 | -1.0218E-01 | 4.5567E-02 | 1.8908E+00 | -7.1979E+00 | 1.3479E+01 | -1.2798E+01 | 4.871E+00 |
| 5 | -16.84 | 7.0889E-05 | 3.7828E-01 | -3.9049E-01 | 1.2281E+00 | -3.2033E+00 | 4.6988E+00 | -2.4997E+00 |
| 7 | 36.67 | -2.7424E-01 | 3.4988E-01 | -2.3451E+00 | 9.2172E+00 | -2.0392E+01 | 2.3099E+01 | -1.0199E+01 |
| 8 | 38.047 | -1.9039E-01 | -4.1807E-01 | 2.1186E+00 | -6.1244E+00 | 1.1022E+01 | -1.2225E+01 | 7.8865E+00 |
| 9 | -13.88 | 4.3829E-02 | -4.4633E-01 | 1.052E+00 | -1.7713E+00 | 1.8427E+00 | -1.2473E+00 | 5.3779E-01 |
| 10 | -89.999 | -4.4009E-02 | -8.7332E-02 | 2.7821E-01 | -4.2727E-01 | 3.3154E-01 | -1.4144E-01 | 3.4021E-02 |
| 11 | -1.6733 | -4.7131E-01 | 2.3008E-01 | -1.6979E-02 | -2.358E-02 | 1.0649E-02 | -2.2329E-03 | 2.6239E-04 |
| 12 | -1 | -3.8467E-01 | 2.716E-01 | -1.5647E-01 | 6.364E-02 | -1.7118E-02 | 2.918E-03 | -2.994E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -2.454E+00 | 2.0764E-01 |
| 9 | -1.3087E-01 | 1.3415E-02 |
| 10 | -4.3468E-03 | 2.2986E-04 |
| 11 | -1.6672E-05 | 4.4645E-07 |
| 12 | 1.6753E-05 | -3.9107E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.63 | mm | 0.0145 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.92 | mm | 0.0234 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.98 | mm | 0.0638 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 76.11 | mm | 0.609 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 15.61 | mm | 0.125 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.67 | mm | 0.0454 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
