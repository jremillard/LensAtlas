# Wide-angle lens, 5 elements, 0.872 mm, f/2

- lens: US11841483B2/embodiment-5
- source: US11841483B2
- example: Embodiment 5 (optical lens 10e), in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.872
- f_number: 2
- half_field_deg: 103
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by RAYS OPTICS INC. from the patent "Optical lens including five lenses of --+-+,
--+++ or --+-+, or six lenses of ---+-+ or --++-+ refractive powers". It has 5 elements and seven
aspheric surfaces. The focal length is 0.872 mm at f/2, with a half field of 103 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 103 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.157 | 0.63 | 1.87 / 40.7 | element 1 |
| 2 | 3.957 | 2.062 | air |  |
| 3 | 45.072 | 0.847 | 1.51 / 56.8 | element 2, asphere |
| 4 | 1.146 | 1.976 | air | asphere |
| 5 | -23.265 | 2.568 | 1.64 / 23.2 | element 3, asphere |
| 6 | -2.404 | 0.1 | air | asphere |
| 7 | infinity | 0.834 | air | stop |
| 8 | 2.589 | 0.613 | 1.64 / 23.1 | element 4, asphere |
| 9 | 0.604 | 2.911 | 1.54 / 56 | element 5, asphere |
| 10 | -2.053 | 0.1 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.1 | infrared cut filter |
| 12 | infinity | 1.205 | air |  |
| 13 | infinity | 0.4 | 1.52 / 64.1 | cover glass |
| 14 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 68.539 | 2.525E-02 | -1.009E-02 | 2.123E-03 | -2.609E-04 | 1.898E-05 | -7.609E-07 | 1.298E-08 |
| 4 | -0.556 | 1.092E-02 | 3.961E-03 | -2.895E-02 | 1.769E-02 | -8.351E-03 | 3.603E-03 | -7.497E-04 |
| 5 | 52.121 | -2.673E-02 | -1.389E-02 | 2.478E-02 | -3.578E-02 | 2.313E-02 | -7.457E-03 | 7.783E-04 |
| 6 | 0.657 | 8.604E-04 | -1.259E-02 | 5.107E-02 | -7.993E-02 | 6.525E-02 | -2.612E-02 | 4.053E-03 |
| 8 | -3.672 | -2.797E-02 | 2.379E-02 | -1.077E-02 | -7.42E-03 | 1.598E-02 | -9.783E-03 | 2.071E-03 |
| 9 | -0.917 | -2.439E-01 | 1.576E-01 | -1.179E-01 | 6.355E-02 | -1.868E-02 | 1.862E-03 | 8.833E-05 |
| 10 | 0.048 | 3.521E-02 | 1.295E-02 | -2.402E-02 | 1.883E-02 | -7.828E-03 | 1.717E-03 | -1.573E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.872 | mm | 0.015 | printed | table 9 and table 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with two decimals. Therefore the focal length is 0.691 % off the printed
  one and the image lies 25 micrometers from its printed place.
- The light comes from more than 90 degrees to the axis at the edge of the field. Rays were traced
  up to 72 degrees: refocused by at most 0.1 mm the blur is at most 2 micrometers.
- The table was read by an AI from the text of the patent and traced before it was taken.
