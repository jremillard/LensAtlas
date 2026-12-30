# Wide-angle lens, 4 elements, 1.232 mm, f/2.01

- lens: US11467373B2/embodiment-1
- source: US11467373B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.232
- f_number: 2.01
- half_field_deg: 51.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 4
elements and 8 aspheric surfaces. The focal length is 1.232 mm at f/2.01, with a half field of 51.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.24 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.454 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.454 | air | printed place of the stop |
| 2 | -2.547 | 0.214 | 1.6153 / 25.94 | 1 in the patent, element 1, asphere |
| 3 | 2.242 | 0.226 | air | 2 in the patent, asphere |
| 4 | 4.496 | 0.876 | 1.5346 / 55.69 | 3 in the patent, element 2, asphere |
| 5 | 123.556 | 0.049 | air | 4 in the patent, asphere |
| 6 | 0.621 | 0.591 | 1.5346 / 55.69 | 5 in the patent, element 3, asphere |
| 7 | -0.955 | 0.04 | air | 6 in the patent, asphere |
| 8 | 2.145 | 0.258 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 0.554 | 0.33 | air | 8 in the patent, asphere |
| 10 | infinity | 0.61 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.227 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -65.466 | 1.7217E+00 | -7.1013E+00 | 5.7505E+01 | -5.1135E+02 | 3.3151E+03 | -1.4003E+04 | 3.6422E+04 |
| 3 | 4.9711 | 3.7563E+00 | -3.3654E+01 | 1.3132E+03 | -3.0853E+04 | 4.5348E+05 | -4.1609E+06 | 2.323E+07 |
| 4 | 32.019 | 4.3098E-01 | 3.4667E+00 | -2.9744E+02 | 7.4932E+03 | -1.0079E+05 | 8.1228E+05 | -4.1088E+06 |
| 5 | -188.23 | -5.0785E+00 | 3.3772E+01 | -2.2963E+02 | 1.2377E+03 | -4.7314E+03 | 1.2115E+04 | -1.9734E+04 |
| 6 | -8.8354 | 1.0156E-02 | -2.0269E+00 | 1.4194E+01 | -6.4267E+01 | 2.1713E+02 | -4.9619E+02 | 6.6369E+02 |
| 7 | -0.6683 | 2.3586E+00 | -2.0524E+01 | 1.1331E+02 | -4.2641E+02 | 1.1669E+03 | -2.2711E+03 | 2.8888E+03 |
| 8 | -199 | 3.6545E-01 | -2.6116E+01 | 2.1433E+02 | -9.8895E+02 | 2.995E+03 | -6.0658E+03 | 7.8464E+03 |
| 9 | -0.82584 | -3.893E+00 | 1.5607E+01 | -4.851E+01 | 1.1352E+02 | -1.9827E+02 | 2.4554E+02 | -2.0007E+02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -5.2972E+04 | 3.2975E+04 |
| 3 | -7.1853E+07 | 9.4096E+07 |
| 4 | 1.2719E+07 | -1.8991E+07 |
| 5 | 1.8546E+04 | -7.6863E+03 |
| 6 | -4.4134E+02 | 1.005E+02 |
| 7 | -2.1052E+03 | 6.627E+02 |
| 8 | -5.8111E+03 | 1.8657E+03 |
| 9 | 9.5104E+01 | -1.9848E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.232 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 51.5 deg | 1.26 | mm | 0.0252 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.24 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.454 leads there.
