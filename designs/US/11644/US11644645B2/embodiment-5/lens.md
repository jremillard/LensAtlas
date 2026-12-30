# Wide-angle lens, 4 elements, 1.415 mm, f/2.2

- lens: US11644645B2/embodiment-5
- source: US11644645B2
- example: Embodiment 5, TABLE-US-00017 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.415
- f_number: 2.2
- half_field_deg: 57.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has
4 elements and 8 aspheric surfaces. The focal length is 1.415 mm at f/2.2, with a half field of 57.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.516 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.95 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.95 | air | printed place of the stop |
| 2 | -8.078 | 0.434 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 4.039 | 0.602 | air | 2 in the patent, asphere |
| 4 | -11.829 | 0.568 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -23.657 | 0.085 | air | 4 in the patent, asphere |
| 6 | 1.244 | 0.878 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -0.816 | 0.03 | air | 6 in the patent, asphere |
| 8 | 1.059 | 0.266 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 0.522 | 0.381 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.573 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -97.028 | 3.8559E-01 | -2.614E-01 | -3.3558E-01 | 1.8712E+00 | -3.639E+00 | 4.0934E+00 | -2.751E+00 |
| 3 | 19.847 | 6.4182E-01 | 4.1625E-01 | -5.5612E+00 | 3.1555E+00 | 1.2969E+02 | -6.4068E+02 | 1.393E+03 |
| 4 | 99 | -4.9423E-01 | 4.2453E+00 | -1.4541E+02 | 2.113E+03 | -1.7478E+04 | 8.087E+04 | -2.0236E+05 |
| 5 | -144.99 | -1.0999E+00 | -2.5699E+00 | 5.0012E+01 | -4.4723E+02 | 2.3825E+03 | -7.9708E+03 | 1.6291E+04 |
| 6 | -6.1684 | -1.7737E-01 | -2.3599E-01 | 2.7783E+00 | -1.2871E+01 | 3.0071E+01 | -3.9626E+01 | 2.89E+01 |
| 7 | -1.6921 | 9.2315E-01 | -3.8864E+00 | 1.4357E+01 | -4.0282E+01 | 7.647E+01 | -9.6482E+01 | 7.8349E+01 |
| 8 | -5.9044 | -3.7717E-01 | -1.5211E+00 | 6.1613E+00 | -1.4573E+01 | 1.988E+01 | -1.4157E+01 | 4.3362E+00 |
| 9 | -3.3673 | -5.4589E-01 | 5.4574E-01 | -4.3853E-01 | 2.0077E-01 | 4.8208E-02 | -1.1707E-01 | 6.0845E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.0245E+00 | -1.6238E-01 |
| 3 | -1.4744E+03 | 6.1179E+02 |
| 4 | 2.4289E+05 | -8.835E+04 |
| 5 | -1.8555E+04 | 8.9937E+03 |
| 6 | -9.6428E+00 | 6.6919E-01 |
| 7 | -3.7205E+01 | 7.8455E+00 |
| 8 | -1.2735E-01 | -9.2003E-02 |
| 9 | -1.3921E-02 | 1.2114E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.415 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 57.5 deg | 1.815 | mm | 0.0363 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.516 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.95 leads there.
