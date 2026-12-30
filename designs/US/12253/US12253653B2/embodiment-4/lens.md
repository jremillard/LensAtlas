# Wide-angle lens, 4 elements, 2.092 mm, f/2.2

- lens: US12253653B2/embodiment-4
- source: US12253653B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.092
- f_number: 2.2
- half_field_deg: 47.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 4
elements and 8 aspheric surfaces. The focal length is 2.092 mm at f/2.2, with a half field of 47.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.255 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.8 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.8 | air | printed place of the stop |
| 2 | 2.19 | 0.545 | 1.67 / 19.39 | 1 in the patent, element 1, asphere |
| 3 | 1.357 | 0.237 | air | 2 in the patent, asphere |
| 4 | 3.526 | 1.451 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 2.913 | 0.032 | air | 4 in the patent, asphere |
| 6 | 1.365 | 1.051 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -0.947 | 0.037 | air | 6 in the patent, asphere |
| 8 | 2.066 | 0.53 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 0.744 | 0.443 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.449 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -25.685 | 3.6343E-01 | 4.158E-01 | -6.311E+00 | 3.1086E+01 | -8.6915E+01 | 1.4855E+02 | -1.5305E+02 |
| 3 | -11.296 | 1.1169E+00 | -3.5058E+00 | 5.6242E+01 | -6.9683E+02 | 5.5758E+03 | -2.7397E+04 | 8.0326E+04 |
| 4 | -13.423 | 2.7579E-01 | -5.5162E+00 | 1.4157E+02 | -2.0989E+03 | 1.9312E+04 | -1.1063E+05 | 3.8138E+05 |
| 5 | -83.68 | 3.9166E-01 | -5.0118E+00 | 1.7068E+01 | -3.7231E+01 | 5.4712E+01 | -5.368E+01 | 3.3828E+01 |
| 6 | -1.7761 | 3.0533E-01 | -3.0198E+00 | 9.6949E+00 | -1.9405E+01 | 2.5184E+01 | -2.1123E+01 | 1.104E+01 |
| 7 | -3.945 | 4.7389E-01 | -1.5582E+00 | 3.5672E+00 | -6.1209E+00 | 6.9827E+00 | -5.0569E+00 | 2.2337E+00 |
| 8 | -0.8541 | 4.8276E-02 | -1.2308E+00 | 1.9858E+00 | -2.4341E+00 | 2.3379E+00 | -1.5071E+00 | 5.8754E-01 |
| 9 | -4.0634 | -1.0805E-01 | -2.2239E-01 | 4.1752E-01 | -3.6331E-01 | 1.8958E-01 | -6.1798E-02 | 1.2318E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 8.7331E+01 | -2.121E+01 |
| 3 | -1.2803E+05 | 8.443E+04 |
| 4 | -7.2075E+05 | 5.7127E+05 |
| 5 | -1.2447E+01 | 2.0526E+00 |
| 6 | -3.2663E+00 | 4.1694E-01 |
| 7 | -5.4894E-01 | 5.7526E-02 |
| 8 | -1.2389E-01 | 1.0806E-02 |
| 9 | -1.3761E-03 | 6.6241E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.092 | mm | 0.00837 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 47.4 deg | 2.214 | mm | 0.0443 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.255 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.8 leads there.
