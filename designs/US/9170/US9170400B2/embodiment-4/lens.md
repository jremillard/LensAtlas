# Miniature camera lens, 6 elements, 5.77 mm, f/2.3

- lens: US9170400B2/embodiment-4
- source: US9170400B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.77
- f_number: 2.3
- half_field_deg: 34.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 5.77 mm at f/2.3, with a half field of 34.8 degrees.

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
- Half field: 34.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.237 | air | stop |
| 2 | 2.99 | 0.593 | 1.535 / 55.7 | element 1, asphere |
| 3 | 25.799 | 0.577 | air | asphere |
| 4 | 10.916 | 0.451 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.202 | 0.424 | air | asphere |
| 6 | 5.78 | 1.323 | 1.544 / 55.9 | element 3, asphere |
| 7 | -13.455 | 0.385 | air | asphere |
| 8 | -14.72 | 0.981 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.622 | 0.252 | air | asphere |
| 10 | -1.424 | 0.509 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.632 | 0.165 | air | asphere |
| 12 | 242.528 | 0.534 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.497 | 0.7 | air | asphere |
| 14 | infinity | 0.37 | 1.517 / 64.2 |  |
| 15 | infinity | 0.539 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 1.2294 | -2.0424E-03 | 4.4841E-04 | -3.4075E-04 | -1.3568E-04 | 2.4605E-04 | -1.3625E-04 |
| 3 | -1 | -1.1488E-03 | 1.175E-03 | -8.4452E-06 | -1.0523E-03 | 6.8866E-04 | -2.6974E-04 |
| 4 | 3 | -5.1594E-02 | 9.8404E-03 | -4.59E-03 | 4.0722E-04 | 2.9488E-04 | -2.1129E-04 |
| 5 | -11.621 | -6.9409E-03 | -2.5185E-03 | 9.0462E-04 | -2.2545E-04 | -1.6309E-05 | 8.5804E-06 |
| 6 | -20 | 8.7555E-03 | -2.4006E-03 | 5.5049E-04 | -3.1963E-04 | 5.497E-05 | -3.3301E-06 |
| 7 | -5.6794 | -1.7746E-02 | -3.5093E-03 | 3.8098E-04 | -1.949E-05 | -5.9731E-07 | 0 |
| 8 | -2.5583 | -2.0012E-02 | -1.7833E-03 | -8.8439E-04 | 4.9856E-04 | -5.6334E-05 | -5.2508E-07 |
| 9 | -2.9292 | 9.5482E-03 | 1.433E-03 | 1.3061E-04 | -4.7334E-06 | -8.1344E-06 | 0 |
| 10 | -3.441 | 2.1019E-02 | 2.465E-04 | -1.0269E-03 | 8.6507E-05 | 1.7154E-05 | -2.5872E-06 |
| 11 | -6.6678 | -1.5556E-02 | 2.5031E-03 | -9.6985E-04 | 1.7164E-04 | -6.4986E-07 | -7.9289E-07 |
| 12 | -1 | -5.2359E-02 | 1.6554E-03 | 8.3551E-04 | -4.4167E-05 | -4.8897E-06 | 3.8641E-07 |
| 13 | -5.9588 | -2.1721E-02 | 2.9792E-03 | -2.7013E-04 | 1.4044E-05 | -4.4447E-07 | 5.2524E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.77 | mm | 0.0231 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.27 | mm | 0.0502 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.25 | mm | 0.058 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.61 | mm | 0.0609 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.26 | mm | 0.0261 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -149.65 | mm | 1.2 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.82 | mm | 0.0226 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
