# Wide-angle lens, 5 elements, 0.834 mm, f/2

- lens: US11841483B2/embodiment-3
- source: US11841483B2
- example: Embodiment 3 (optical lens 10c), in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.834
- f_number: 2
- half_field_deg: 107.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by RAYS OPTICS INC. from the patent "Optical lens including five lenses of --+-+,
--+++ or --+-+, or six lenses of ---+-+ or --++-+ refractive powers". It has 5 elements and eight
aspheric surfaces. The focal length is 0.834 mm at f/2, with a half field of 107.5 degrees.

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
- Half field: 107.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.547 | 0.646 | 1.87 / 40.7 | element 1 |
| 2 | 4.198 | 2.419 | air |  |
| 3 | -5.136 | 1.161 | 1.54 / 56 | element 2, asphere |
| 4 | 2.076 | 1.549 | air | asphere |
| 5 | 10.032 | 2.647 | 1.66 / 20.4 | element 3, asphere |
| 6 | -4.61 | 0.812 | air | asphere |
| 7 | infinity | 0.474 | air | stop |
| 8 | 15.312 | 0.5 | 1.66 / 20.4 | element 4, asphere |
| 9 | 1.801 | 0.03 | air | asphere |
| 10 | 1.541 | 1.427 | 1.54 / 56 | element 5, asphere |
| 11 | -1.519 | 0.533 | air | asphere |
| 12 | infinity | 0.21 | 1.52 / 64.1 | infrared cut filter |
| 13 | infinity | 1.646 | air |  |
| 14 | infinity | 0.4 | 1.52 / 64.1 | cover glass |
| 15 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.255E-02 | -1.44E-02 | 1.444E-03 | -8E-05 | 2.335E-06 | -2.743E-08 |
| 4 | 0 | 6.978E-02 | 1.402E-01 | -1.24E-01 | 4.116E-02 | -6.26E-03 | 3.35E-04 |
| 5 | 0 | 1.71E-02 | 2.491E-03 | -3.918E-03 | 1.661E-03 | -2.591E-04 | 0 |
| 6 | 0 | 1.232E-02 | -4.867E-04 | -1.849E-03 | 2.923E-04 | 0 | 0 |
| 8 | 0 | 2.275E-02 | -1.322E-01 | 1.563E-01 | -1.185E-01 | 3.054E-02 | 0 |
| 9 | 0 | -1.588E-01 | 5.965E-02 | -1.351E-02 | -3.637E-03 | 0 | 0 |
| 10 | 0 | -2.587E-01 | 1.648E-01 | -1.068E-01 | 4.536E-02 | -9.294E-03 | 0 |
| 11 | 0 | 3.004E-02 | 1.431E-02 | -3.521E-02 | 4.742E-02 | -2.734E-02 | 6.684E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.834 | mm | 0.014 | printed | table 5 and table 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with two decimals. Therefore the focal length is 1.33 % off the printed
  one and the image lies 3 micrometers from its printed place.
- The light comes from more than 90 degrees to the axis at the edge of the field. Rays were traced
  up to 72 degrees: refocused by at most 0.1 mm the blur is at most 3 micrometers.
- The table was read by an AI from the text of the patent and traced before it was taken.
