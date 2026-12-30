# Miniature camera lens, 4 elements, 2.256 mm, f/2.2

- lens: US12253653B2/embodiment-2
- source: US12253653B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.256
- f_number: 2.2
- half_field_deg: 44.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.256 mm at f/2.2, with a half field of
44.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.565 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 1.196 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.196 | air | printed place of the stop |
| 2 | 1.003 | 0.631 | 1.67 / 19.39 | 1 in the patent, element 1, asphere |
| 3 | 0.566 | 0.524 | air | 2 in the patent, asphere |
| 4 | 1.671 | 1.79 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 1.367 | 0.023 | air | 4 in the patent, asphere |
| 6 | 1.083 | 0.539 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -0.764 | 0.026 | air | 6 in the patent, asphere |
| 8 | 0.541 | 0.125 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 0.359 | 0.443 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.806 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -6.3524 | 5.1697E-01 | 2.4206E-01 | -6.328E+00 | 3.1178E+01 | -8.6828E+01 | 1.4845E+02 | -1.5278E+02 |
| 3 | -7.8466 | 3.346E+00 | -1.362E+01 | 6.908E+01 | -6.1958E+02 | 5.4398E+03 | -2.8227E+04 | 8.0662E+04 |
| 4 | -20.258 | 4.5523E-01 | -3.1855E+00 | 1.0752E+02 | -1.9454E+03 | 1.9289E+04 | -1.12E+05 | 3.8078E+05 |
| 5 | -49.92 | 2.2266E-01 | -4.8556E+00 | 1.7086E+01 | -3.7256E+01 | 5.4714E+01 | -5.3668E+01 | 3.3824E+01 |
| 6 | -7.743 | 5.4243E-01 | -2.9982E+00 | 9.4267E+00 | -1.926E+01 | 2.5141E+01 | -2.1139E+01 | 1.105E+01 |
| 7 | -9.9378 | 8.54E-01 | -1.6727E+00 | 3.4969E+00 | -6.1315E+00 | 6.987E+00 | -5.0527E+00 | 2.2354E+00 |
| 8 | -20.891 | 2.1718E-01 | -1.113E+00 | 1.9969E+00 | -2.4915E+00 | 2.3095E+00 | -1.504E+00 | 5.8994E-01 |
| 9 | -9.5803 | -4.7307E-02 | -2.6527E-01 | 4.132E-01 | -3.6344E-01 | 1.8931E-01 | -6.1961E-02 | 1.229E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 8.6623E+01 | -2.0755E+01 |
| 3 | -1.1761E+05 | 6.7436E+04 |
| 4 | -7.0291E+05 | 5.4419E+05 |
| 5 | -1.2461E+01 | 2.0612E+00 |
| 6 | -3.2582E+00 | 4.1628E-01 |
| 7 | -5.4889E-01 | 5.6979E-02 |
| 8 | -1.2019E-01 | 1.0138E-02 |
| 9 | -1.339E-03 | 1.2406E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.256 | mm | 0.00902 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.8 deg | 2.214 | mm | 0.0443 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- Corrected on 2026-12-30: the stop is 0.565 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 1.196 leads there. At half to two thirds of the field the
  light spot is now 4.3 micrometers (rms radius); before, it was 60.
