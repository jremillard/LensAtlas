# Wide-angle lens, 6 elements, 0.885 mm, f/2

- lens: US11841483B2/embodiment-4
- source: US11841483B2
- example: Embodiment 4 (optical lens 10d), in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.885
- f_number: 2
- half_field_deg: 103
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by RAYS OPTICS INC. from the patent "Optical lens including five lenses of --+-+,
--+++ or --+-+, or six lenses of ---+-+ or --++-+ refractive powers". It has 6 elements and nine
aspheric surfaces. The focal length is 0.885 mm at f/2, with a half field of 103 degrees.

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
| 1 | 12.051 | 0.63 | 1.8 / 39.6 | element 1 |
| 2 | 3.803 | 2.026 | air |  |
| 3 | 90.962 | 0.758 | 1.51 / 56.8 | element 2, asphere |
| 4 | 1.337 | 1.723 | air | asphere |
| 5 | -12.427 | 2.088 | 1.54 / 56 | element 3, asphere |
| 6 | 6.022 | 0.1 | air | asphere |
| 7 | 1.805 | 1.023 | 1.64 / 23 | element 4, asphere |
| 8 | -3.641 | 0.1 | air | asphere |
| 9 | infinity | 0.256 | air | stop |
| 10 | 20.383 | 0.604 | 1.64 / 23.1 | element 5, asphere |
| 11 | 0.573 | 3.015 | 1.54 / 56 | element 6, asphere |
| 12 | -1.486 | 0.1 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.1 | infrared cut filter |
| 14 | infinity | 1.205 | air |  |
| 15 | infinity | 0.4 | 1.52 / 64.1 | cover glass |
| 16 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -46.838 | -9.221E-03 | 4.511E-03 | -8.833E-04 | 1.075E-04 | -7.869E-06 | 3.097E-07 | -4.854E-09 |
| 4 | -0.587 | -6.826E-02 | 4.154E-02 | -5.328E-02 | 5.375E-02 | -2.977E-02 | 8.498E-03 | -9.702E-04 |
| 5 | -24.722 | -6.273E-02 | 2.857E-02 | -4.191E-02 | 3.912E-02 | -2.164E-02 | 6.165E-03 | -6.795E-04 |
| 6 | -31.527 | -1.185E-01 | 2.611E-02 | -8.234E-04 | -2.119E-04 | 0 | 0 | 0 |
| 7 | 0.823 | -4.445E-02 | 1.491E-02 | -2.948E-04 | -7.139E-03 | 3.512E-03 | 5.362E-05 | 0 |
| 8 | -28.215 | 1.859E-01 | -7.617E-02 | 1.678E-01 | -3.063E-01 | 5.95E-01 | -7.587E-01 | 4.435E-01 |
| 10 | 89.777 | 1.748E-01 | -3.893E-01 | 7.875E-01 | -1.366E+00 | 1.716E+00 | -1.254E+00 | 3.865E-01 |
| 11 | -0.942 | 1.28E-01 | -9.108E-01 | 1.568E+00 | -1.637E+00 | 1.055E+00 | -3.796E-01 | 5.785E-02 |
| 12 | -0.368 | 5.618E-02 | -1.484E-03 | -1.108E-02 | 1.382E-02 | -7.127E-03 | 1.824E-03 | -1.835E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.885 | mm | 0.015 | printed | table 7 and table 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with two decimals. Therefore the focal length is 0.314 % off the printed
  one and the image lies 3 micrometers from its printed place.
- The light comes from more than 90 degrees to the axis at the edge of the field. Rays were traced
  up to 72 degrees: refocused by at most 0.1 mm the blur is at most 1.2 micrometers.
- The table was read by an AI from the text of the patent and traced before it was taken.
