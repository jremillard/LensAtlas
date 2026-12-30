# Wide-angle lens, 5 elements, 0.955 mm, f/2.08

- lens: US12313823B2/embodiment-3
- source: US12313823B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.955
- f_number: 2.08
- half_field_deg: 97.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 5
elements and 6 aspheric surfaces. The focal length is 0.955 mm at f/2.08, with a half field of 97.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.196 behind surface 7, as printed in the patent. The patent counts it from the front of the
  first lens: 7.965 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 97.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -7.965 | air | printed place of the stop |
| 2 | 12.342 | 1 | 1.6886 / 52.1 | 1 in the patent, element 1 |
| 3 | 2.905 | 2.252 | air | 2 in the patent |
| 4 | -6.921 | 0.7 | 1.544 / 55.9 | 3 in the patent, element 2, asphere |
| 5 | 1.731 | 2.178 | air | 4 in the patent, asphere |
| 6 | 3.433 | 1.639 | 1.8986 / 21.88 | 5 in the patent, element 3 |
| 7 | -9.208 | 0.121 | air | 6 in the patent |
| 8 | 3.223 | 0.7 | 1.6613 / 76.27 | 7 in the patent, element 4, asphere |
| 9 | 0.658 | 0 | air | 8 in the patent, asphere |
| 10 | 0.658 | 1.561 | 1.544 / 55.9 | 9 in the patent, element 5, asphere |
| 11 | -2.137 | 0.5 | air | 10 in the patent, asphere |
| 12 | infinity | 0.4 | 1.5233 / 54.52 | 11 in the patent |
| 13 | infinity | 0.3 | air | 12 in the patent |
| 14 | infinity | 0.4 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.659 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -90 | 3.2078E-02 | -8.6737E-03 | 5.0947E-04 | 2.2766E-04 | -5.9518E-05 | 6.0128E-06 | -2.3539E-07 |
| 5 | -0.037431 | 1.155E-01 | -1.5271E-01 | 2.1083E-01 | -1.8102E-01 | 8.2815E-02 | -1.8832E-02 | 1.6342E-03 |
| 8 | -4.6439 | -3.014E-02 | 3.5109E-02 | -1.0336E-01 | 1.743E-01 | -1.5125E-01 | 5.7395E-02 | -8.3677E-03 |
| 9 | -0.68018 | -2.2182E-01 | -1.4676E-01 | 3.8488E-01 | -8.4103E-01 | 9.6251E-01 | -6.0045E-01 | 1.352E-01 |
| 10 | -0.68018 | -2.2182E-01 | -1.4676E-01 | 3.8488E-01 | -8.4103E-01 | 9.6251E-01 | -6.0045E-01 | 1.352E-01 |
| 11 | -1.5826 | 3.1419E-02 | -6.3135E-02 | 1.5606E-01 | -1.7839E-01 | 1.0371E-01 | -2.8589E-02 | 3.1232E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.955 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.746 | mm | 0.046 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.466 | mm | 0.0197 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.942 | mm | 0.0235 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.392 | mm | 0.0111 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.149 | mm | 0.00919 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Image height 1.92 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Corrected on 2026-12-30: the stop is 0.196 behind surface 7; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The printed distance of 7.965 leads there, and the picture away from
  its middle is only sharp with the stop at this place, in all examples of the patent. At half to
  two thirds of the field the light spot is now 13 micrometers (rms radius); before, the light did
  not get through.
