# Miniature camera lens, 6 elements, 3.592 mm, f/2.34

- lens: US11221465B2/embodiment-3
- source: US11221465B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.592
- f_number: 2.34
- half_field_deg: 42.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.592 mm at f/2.34, with a half field
of 42.35 degrees.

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
- Half field: 42.355 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.112 | air | stop in the patent, stop |
| 2 | 2.095 | 0.263 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 2.684 | 0.031 | air | 2 in the patent, asphere |
| 4 | 1.806 | 0.391 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 4.779 | 0.334 | air | 4 in the patent, asphere |
| 6 | -3.278 | 0.25 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | -3.355 | 0.172 | air | 6 in the patent, asphere |
| 8 | -2.765 | 0.388 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -2.147 | 0.025 | air | 8 in the patent, asphere |
| 10 | -3.965 | 0.224 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -6.544 | 0.499 | air | 10 in the patent, asphere |
| 12 | 1.532 | 0.768 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.216 | 0.954 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 3.4975 | -5.7775E-03 | -8.3081E-02 | 2.9047E-01 | -7.1167E-01 | -1.1446E+00 | 5.264E+00 | -4.5394E+00 |
| 3 | 8.7126 | 3.6897E-01 | -7.1121E-01 | -1.9432E-01 | 1.6342E+00 | -1.4566E+00 | 1.2315E+00 | -3.2786E+00 |
| 4 | 2.7672 | 3.4133E-01 | -8.0389E-01 | 1.707E-01 | 1.3506E+00 | -1.2488E+00 | -1.0692E+00 | -1.5448E-01 |
| 5 | 38.566 | -8.6553E-02 | -9.3136E-02 | 4.5921E-02 | -5.0939E-01 | -4.9321E-01 | 4.4633E+00 | -5.4055E+00 |
| 6 | 6.3659 | -1.4956E-01 | -1.3693E-03 | 1.3171E-01 | 2.6483E-01 | -8.5037E-01 | 4.0829E+00 | -3.3702E+00 |
| 7 | 0.70392 | -9.3489E-03 | -8.9269E-02 | 1.2555E-01 | 2.583E-01 | -4.6423E-02 | 3.8659E-01 | -3.9287E-01 |
| 8 | -33.737 | -7.8962E-02 | 9.2717E-02 | -1.7522E-02 | -5.3526E-02 | 1.0438E-02 | 1.3067E-01 | -9.8811E-02 |
| 9 | 1.4102 | -5.0911E-02 | 8.4817E-02 | 6.7177E-03 | -5.7337E-03 | 1.8916E-03 | -5.2497E-04 | -1.3945E-03 |
| 10 | -48.239 | -4.3016E-02 | -1.2191E-02 | 2.8998E-03 | 1.0193E-03 | -2.3705E-03 | 6.4879E-04 | 5.5124E-04 |
| 11 | -18.571 | 1.4764E-02 | -2.232E-02 | -4.1047E-04 | 7.6731E-04 | 3.9673E-04 | 1.2459E-04 | -7.9092E-05 |
| 12 | -6.6203 | -8.0995E-02 | 1.0935E-02 | 1.7661E-04 | -3.6496E-05 | -5.3093E-06 | -1.4926E-06 | 2.1758E-07 |
| 13 | -3.9965 | -4.7392E-02 | 7.8946E-03 | -1.0882E-03 | 5.8116E-05 | 5.4401E-07 | -4.3385E-08 | 6.9235E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.592 | mm | 0.0144 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.355 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
