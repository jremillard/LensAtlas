# Wide-angle lens, 6 elements, 0.896 mm, f/2

- lens: US11841483B2/embodiment-1
- source: US11841483B2
- example: Embodiment 1 (optical lens 10a), in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.896
- f_number: 2
- half_field_deg: 103
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by RAYS OPTICS INC. from the patent "Optical lens including five lenses of --+-+,
--+++ or --+-+, or six lenses of ---+-+ or --++-+ refractive powers". It has 6 elements and eight
aspheric surfaces. The focal length is 0.896 mm at f/2, with a half field of 103 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 103 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.509 | 0.608 | 1.83 / 42.7 | element 1 |
| 2 | 3.945 | 2.421 | air |  |
| 3 | -3.979 | 0.65 | 1.54 / 56 | element 2, asphere |
| 4 | 2.306 | 1.773 | air | asphere |
| 5 | -3.866 | 0.5 | 1.54 / 56 | element 3, asphere |
| 6 | 7.461 | 0.1 | air | asphere |
| 7 | 4.576 | 2.044 | 1.85 / 23.8 | element 4 |
| 8 | -4.576 | 0.18 | air |  |
| 9 | infinity | 0.383 | air | stop |
| 10 | 2.694 | 0.668 | 1.64 / 23 | element 5, asphere |
| 11 | 0.652 | 0.008 | 1.5 / 56 | adhesive layer, asphere |
| 12 | 0.652 | 2.705 | 1.54 / 56 | element 6, asphere |
| 13 | -1.895 | 0.1 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.1 | infrared cut filter |
| 15 | infinity | 1.705 | air |  |
| 16 | infinity | 0.4 | 1.52 / 64.1 | cover glass |
| 17 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -96.062 | 5.598E-02 | -3.217E-02 | 1.074E-02 | -2.333E-03 | 3.415E-04 | -3.337E-05 | 2.08E-06 | -7.463E-08 | 1.169E-09 |
| 4 | -0.295 | 1.657E-01 | -1.434E-01 | 4.676E-02 | 8.238E-03 | -1.436E-02 | 5.958E-03 | -1.144E-03 | 8.498E-05 | 0 |
| 5 | -89.878 | -2.369E-01 | 2.006E-01 | -1.51E-01 | 9.733E-02 | -4.482E-02 | 1.188E-02 | -1.308E-03 | 0 | 0 |
| 6 | -99 | -4.16E-02 | 8.072E-03 | 3.941E-02 | -3.247E-02 | 7.643E-03 | 9.81E-04 | -4.307E-04 | 0 | 0 |
| 10 | -10.129 | 2.066E-02 | -3.863E-02 | 3.778E-02 | -2.147E-02 | 5.217E-03 | 0 | 0 | 0 | 0 |
| 11 | -1.272 | -3.445E-02 | 7.747E-03 | 7.685E-03 | -5.493E-03 | 1.458E-03 | 0 | 0 | 0 | 0 |
| 12 | -1.272 | -3.445E-02 | 7.747E-03 | 7.685E-03 | -5.493E-03 | 1.458E-03 | 0 | 0 | 0 | 0 |
| 13 | -0.29 | 2.693E-02 | 1.277E-02 | -2.2E-02 | 1.716E-02 | -7.312E-03 | 1.661E-03 | -1.586E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.896 | mm | 0.015 | printed | table 1 and table 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with two decimals. Therefore the focal length is 1.49 % off the printed
  one and the image lies 1 micrometers from its printed place.
- The light comes from more than 90 degrees to the axis at the edge of the field. Rays were traced
  up to 72 degrees: refocused by at most 0.1 mm the blur is at most 2.6 micrometers.
- The table was read by an AI from the text of the patent and traced before it was taken.
