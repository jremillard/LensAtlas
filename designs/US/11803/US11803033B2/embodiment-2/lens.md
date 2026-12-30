# Wide-angle lens, 5 elements, 2.102 mm, f/2.25

- lens: US11803033B2/embodiment-2
- source: US11803033B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.102
- f_number: 2.25
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.102 mm at f/2.25, with a half field
of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.631 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.951 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.951 | air | printed place of the stop |
| 2 | -9.425 | 0.32 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 5.61 | 0.631 | air | 2 in the patent, asphere |
| 4 | 3.609 | 0.556 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -2.874 | 0.221 | air | 4 in the patent, asphere |
| 6 | 3.437 | 0.23 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | 2.497 | 0.115 | air | 6 in the patent, asphere |
| 8 | -7.864 | 1.219 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -0.843 | 0.089 | air | 8 in the patent, asphere |
| 10 | 1.825 | 0.498 | 1.67 / 19.39 | 9 in the patent, element 5, asphere |
| 11 | 0.719 | 0.5 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.521 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 6.3793 | 3.2503E-01 | -1.9541E-01 | -6.0024E-02 | 6.1925E-01 | -1.1682E+00 | 1.1917E+00 | -7.0006E-01 |
| 3 | -7.9169 | 4.3844E-01 | 3.6827E-01 | -3.2247E+00 | 1.3579E+01 | -3.4583E+01 | 5.6165E+01 | -5.4242E+01 |
| 4 | -3.1915 | 2.9669E-01 | -6.736E+00 | 9.2906E+01 | -7.9615E+02 | 4.3275E+03 | -1.4942E+04 | 3.1621E+04 |
| 5 | -8.0082 | -9.8389E-02 | -2.611E+00 | 2.8558E+01 | -1.7123E+02 | 6.1159E+02 | -1.3385E+03 | 1.7554E+03 |
| 6 | -56.001 | -3.395E-01 | 4.2611E-01 | -9.2226E-01 | -1.4054E+00 | 1.1661E+01 | -2.7195E+01 | 3.3271E+01 |
| 7 | -16.586 | -2.085E-01 | 2.025E-01 | 1.0407E-01 | -1.3106E+00 | 3.4432E+00 | -4.8041E+00 | 3.7803E+00 |
| 8 | 10.577 | 8.1878E-02 | -2.068E-01 | 6.1567E-01 | -6.4539E-01 | -2.3441E-02 | 6.0615E-01 | -5.4504E-01 |
| 9 | -2.404 | -1.2163E-01 | 2.9145E-01 | -8.9606E-01 | 1.7716E+00 | -2.189E+00 | 1.6843E+00 | -7.6724E-01 |
| 10 | -17.602 | -1.4902E-01 | 8.0359E-02 | -1.5378E-01 | 2.6611E-01 | -3.0288E-01 | 2.0097E-01 | -7.5572E-02 |
| 11 | -4.1608 | -1.9058E-01 | 1.819E-01 | -1.3595E-01 | 6.9156E-02 | -2.3654E-02 | 5.333E-03 | -7.5636E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.189E-01 | -2.8136E-02 |
| 3 | 2.7519E+01 | -5.6068E+00 |
| 4 | -3.7284E+04 | 1.8712E+04 |
| 5 | -1.2686E+03 | 3.8977E+02 |
| 6 | -2.197E+01 | 6.1791E+00 |
| 7 | -1.5675E+00 | 2.6404E-01 |
| 8 | 2.1122E-01 | -3.2105E-02 |
| 9 | 1.8718E-01 | -1.873E-02 |
| 10 | 1.5016E-02 | -1.2253E-03 |
| 11 | 6.0699E-05 | -2.0815E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.102 | mm | 0.00841 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 60.0 deg | 2.94 | mm | 0.0588 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.631 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.951 leads there.
