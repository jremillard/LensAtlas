# Wide-angle lens, 5 elements, 1.653 mm, f/2.23

- lens: US11487083B2/embodiment-3
- source: US11487083B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.653
- f_number: 2.23
- half_field_deg: 59.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 5
elements and 10 aspheric surfaces. The focal length is 1.653 mm at f/2.23, with a half field of 59.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.358 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.869 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.869 | air | printed place of the stop |
| 2 | -15.664 | 0.511 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 2.458 | 0.353 | air | 2 in the patent, asphere |
| 4 | 4.622 | 0.819 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -0.86 | 0.06 | air | 4 in the patent, asphere |
| 6 | -45.412 | 0.21 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | 4.321 | 0.129 | air | 6 in the patent, asphere |
| 8 | -1.852 | 0.986 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -0.921 | 0.096 | air | 8 in the patent, asphere |
| 10 | 1.161 | 0.417 | 1.661 / 20.53 | 9 in the patent, element 5, asphere |
| 11 | 0.659 | 0.5 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.292 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 10 | 2.7406E-01 | -1.9504E-01 | 1.3392E-01 | -4.1791E-02 | 3.5189E-03 | 0 | 0 |
| 3 | -22 | 8.9952E-01 | -1.9148E+00 | 3.1481E+01 | -3.1436E+02 | 1.8173E+03 | -5.8234E+03 | 9.768E+03 |
| 4 | -10.624 | 9.6907E-02 | -1.1679E+00 | 1.0549E+01 | -5.0233E+01 | 8.3762E+01 | 0 | 0 |
| 5 | -1.5927 | 3.6301E-01 | -5.9742E+00 | 3.2717E+01 | -1.0469E+02 | 1.919E+02 | -1.9089E+02 | 7.9398E+01 |
| 6 | -51 | 4.5108E-01 | -7.3428E+00 | 3.0429E+01 | -7.26E+01 | 9.777E+01 | -7.013E+01 | 2.1504E+01 |
| 7 | -2.2896 | 5.151E-01 | -4.2748E+00 | 1.345E+01 | -2.5213E+01 | 2.7949E+01 | -1.685E+01 | 4.2512E+00 |
| 8 | -23 | 2.861E-01 | -4.1953E-01 | 2.8936E-01 | 5.2322E-02 | -1.0323E-01 | 0 | 0 |
| 9 | -0.98897 | -5.0558E-01 | 2.6576E+00 | -7.9804E+00 | 1.5262E+01 | -1.8509E+01 | 1.3654E+01 | -5.5E+00 |
| 10 | -10 | -4.2727E-01 | 3.0015E-01 | -1.1654E-01 | -1.754E-01 | 2.1659E-01 | -9.333E-02 | 1.5771E-02 |
| 11 | -2.876 | -5.0509E-01 | 7.1524E-01 | -7.3217E-01 | 5.0464E-01 | -2.3263E-01 | 7.0166E-02 | -1.3151E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | -6.6154E+03 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 9.1772E-01 | 0 |
| 10 | 0 | 0 |
| 11 | 1.366E-03 | -5.8206E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.653 | mm | 0.00661 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 59.9 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Corrected on 2026-12-30: the stop is 0.358 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.869 leads there. At half to two thirds of the field the
  light spot is now 2.5 micrometers (rms radius); before, it was 5.8.
