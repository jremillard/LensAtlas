# Miniature camera lens, 6 elements, 3.495 mm, f/1.8

- lens: US12105266B2/embodiment-3
- source: US12105266B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.495
- f_number: 1.8
- half_field_deg: 42.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.495 mm at f/1.8, with a half field of
42.05 degrees.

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
- Half field: 42.045 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.322 | air | stop in the patent, stop |
| 2 | 1.365 | 0.537 | 1.497 / 81.66 | 1 in the patent, element 1, asphere |
| 3 | 5.714 | 0.351 | air | 2 in the patent, asphere |
| 4 | -7.71 | 0.2 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 139.977 | 0.107 | air | 4 in the patent, asphere |
| 6 | 16.414 | 0.256 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 8.441 | 0.06 | air | 6 in the patent, asphere |
| 8 | 1.966 | 0.241 | 1.6153 / 25.94 | 7 in the patent, element 4, asphere |
| 9 | 1.718 | 0.202 | air | 8 in the patent, asphere |
| 10 | 40.704 | 0.544 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -1.392 | 0.507 | air | 10 in the patent, asphere |
| 12 | -4.137 | 0.322 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 1.774 | 0.283 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.471 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.58827 | -1.2646E-02 | 3.7994E-01 | -2.0651E+00 | 7.1611E+00 | -1.5823E+01 | 2.2274E+01 | -1.9359E+01 |
| 3 | 21.898 | -1.22E-02 | -2.0908E-01 | 1.6476E+00 | -7.9508E+00 | 2.2854E+01 | -4.0289E+01 | 4.2543E+01 |
| 4 | -225.7 | -2.5069E-02 | -1.1498E+00 | 1.1687E+01 | -6.2504E+01 | 2.071E+02 | -4.2993E+02 | 5.4248E+02 |
| 5 | 311.69 | -9.8896E-02 | 1.0127E+00 | -9.8283E+00 | 5.5276E+01 | -1.8379E+02 | 3.7733E+02 | -4.7073E+02 |
| 6 | 126.42 | -3.2586E-02 | 9.614E-01 | -1.3443E+01 | 7.2471E+01 | -2.3122E+02 | 4.5996E+02 | -5.5964E+02 |
| 7 | -470.63 | -4.1162E-01 | 2.844E+00 | -1.3402E+01 | 3.7884E+01 | -7.1309E+01 | 8.9299E+01 | -7.1635E+01 |
| 8 | -64.697 | -4.4932E-01 | 1.1422E+00 | -2.8262E+00 | 4.7296E+00 | -6.0962E+00 | 6.3492E+00 | -4.4612E+00 |
| 9 | -44.428 | -1.9057E-01 | -4.2247E-01 | 2.3251E+00 | -5.6579E+00 | 7.6995E+00 | -6.025E+00 | 2.7011E+00 |
| 10 | 671.4 | -2.0693E-01 | 1.1817E-01 | 4.1836E-01 | -1.2642E+00 | 1.451E+00 | -8.8283E-01 | 3.0536E-01 |
| 11 | -2.4831 | 3.5542E-02 | -2.3382E-01 | 7.5902E-01 | -9.8914E-01 | 7.0242E-01 | -2.969E-01 | 7.4697E-02 |
| 12 | -1.1337 | -3.0516E-01 | 3.8066E-01 | -3.0681E-01 | 1.6392E-01 | -5.5888E-02 | 1.203E-02 | -1.5874E-03 |
| 13 | -14.509 | -1.4486E-01 | 1.1626E-01 | -6.8437E-02 | 2.5637E-02 | -6.2142E-03 | 9.7535E-04 | -9.8046E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 9.4746E+00 | -2.009E+00 |
| 3 | -2.4707E+01 | 6.058E+00 |
| 4 | -3.7951E+02 | 1.1272E+02 |
| 5 | 3.2748E+02 | -9.7217E+01 |
| 6 | 3.8034E+02 | -1.099E+02 |
| 7 | 3.3567E+01 | -6.9789E+00 |
| 8 | 1.704E+00 | -2.5847E-01 |
| 9 | -6.4681E-01 | 6.4266E-02 |
| 10 | -5.7383E-02 | 4.5899E-03 |
| 11 | -1.0339E-02 | 6.067E-04 |
| 12 | 1.1755E-04 | -3.7511E-06 |
| 13 | 6.0374E-06 | -1.8145E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.495 | mm | 0.014 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.458 | mm | 0.0277 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.8 | mm | 0.0864 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -32.177 | mm | 0.257 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -34.778 | mm | 0.278 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.475 | mm | 0.0198 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.272 | mm | 0.0182 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.045 deg | 3.269 | mm | 0.0654 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element2` (calculated -10.9008), `f_element4` (calculated -35.1434): focal
  length evidently computed at the 550 nm 'd line' the patent defines, printed index is the true
  d-line value (about 1% low).
- **Doubtful value** `ih` (calculated 3.3646): the printed height may be that of the image sensor,
  or a rounded field angle.
