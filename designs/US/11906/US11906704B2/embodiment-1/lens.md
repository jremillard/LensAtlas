# Wide-angle lens, 6 elements, 2.918 mm, f/2.15

- lens: US11906704B2/embodiment-1
- source: US11906704B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.918
- f_number: 2.15
- half_field_deg: 51.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Raytech Optical (Changzhou) Co., Ltd from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 2.918 mm at f/2.15, with a half field
of 51.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.09 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 1.644 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.644 | air | printed place of the stop |
| 2 | -4.951 | 0.554 | 1.5661 / 37.71 | 1 in the patent, element 1, asphere |
| 3 | -15.286 | 0.891 | air | 2 in the patent, asphere |
| 4 | 1.912 | 0.331 | 1.5346 / 55.69 | 3 in the patent, element 2, asphere |
| 5 | 4.443 | 0.225 | air | 4 in the patent, asphere |
| 6 | 9.722 | 0.695 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -2.016 | 0.085 | air | 6 in the patent, asphere |
| 8 | 24.589 | 0.25 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 4.934 | 0.9 | air | 8 in the patent, asphere |
| 10 | -2.108 | 0.662 | 1.5346 / 55.69 | 9 in the patent, element 5, asphere |
| 11 | -0.677 | 0.067 | air | 10 in the patent, asphere |
| 12 | 14.181 | 0.354 | 1.5661 / 37.71 | 11 in the patent, element 6, asphere |
| 13 | 0.716 | 0.55 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.199 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.1127 | 1.1228E-01 | -3.7109E-02 | 1.4955E-02 | -4.7979E-03 | 1.1781E-03 | -1.9867E-04 | 1.4653E-05 |
| 3 | 57.206 | 1.6311E-01 | -3.1897E-02 | 2.1465E-02 | -3.6603E-03 | 2.7388E-03 | 5.3298E-04 | -9.6016E-04 |
| 4 | 1.0121 | 6.9851E-02 | -2.6522E-02 | 1.3315E-01 | -1.2673E-01 | -2.7958E-01 | 8.1962E-01 | -5.8125E-01 |
| 5 | 22.686 | 4.7418E-02 | 3.6676E-02 | -2.9137E-01 | 1.4505E+00 | -3.5551E+00 | 4.5373E+00 | -2.3279E+00 |
| 6 | 97.454 | -2.4104E-02 | -3.7267E-02 | -1.2765E-01 | 3.2444E-01 | -5.9418E-01 | 4.6996E-01 | -5.7148E-02 |
| 7 | 1.6777 | -2.0686E-01 | 4.7206E-01 | -1.0761E+00 | 1.5677E+00 | -1.3599E+00 | 6.1153E-01 | -9.7321E-02 |
| 8 | 76.949 | -3.3587E-01 | 4.2734E-01 | -8.4069E-01 | 8.7173E-01 | -8.9404E-03 | -9.6024E-01 | 1.0027E+00 |
| 9 | -73.062 | -6.7871E-02 | 3.3163E-02 | -8.8733E-02 | 1.6675E-01 | -1.6641E-01 | 1.1305E-01 | -4.4198E-02 |
| 10 | -1.2588 | -1.26E-01 | 8.2327E-02 | -5.5683E-02 | 1.2774E-01 | -1.2588E-01 | 5.1236E-02 | -6.0187E-03 |
| 11 | -4.1465 | -2.6247E-01 | 2.8898E-01 | -3.528E-01 | 3.7269E-01 | -2.4031E-01 | 9.3404E-02 | -2.1858E-02 |
| 12 | 33.132 | -1.0651E-01 | -1.1831E-02 | 4.092E-02 | -1.8889E-02 | -2.5809E-03 | 4.7254E-03 | -1.5322E-03 |
| 13 | -5.7706 | -5.3528E-02 | 7.1597E-03 | 6.9688E-03 | -5.1242E-03 | 1.6605E-03 | -3.0984E-04 | 3.4181E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -3.6227E-01 | 0 |
| 9 | 6.8069E-03 | 0 |
| 10 | -1.2552E-03 | 2.7855E-04 |
| 11 | 2.8645E-03 | -1.6225E-04 |
| 12 | 2.1249E-04 | -1.115E-05 |
| 13 | -2.078E-06 | 5.3672E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.918 | mm | 0.0117 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 51.9 deg | 3.6 | mm | 0.072 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 1.09 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 1.644 leads there. At half to two thirds of the field the
  light spot is now 1.2 micrometers (rms radius); before, it was 13.
