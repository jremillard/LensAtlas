# Wide-angle lens, 4 elements, 1.216 mm, f/2.2

- lens: US11366293B2/embodiment-2
- source: US11366293B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.216
- f_number: 2.2
- half_field_deg: 51
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 4
elements and 8 aspheric surfaces. The focal length is 1.216 mm at f/2.2, with a half field of 51
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.157 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.772 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.772 | air | printed place of the stop |
| 2 | 1.747 | 0.615 | 1.67 / 19.39 | 1 in the patent, element 1, asphere |
| 3 | 0.558 | 0.162 | air | 2 in the patent, asphere |
| 4 | 2.425 | 0.778 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 0.808 | 0.04 | air | 4 in the patent, asphere |
| 6 | 0.342 | 0.65 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -0.489 | 0.148 | air | 6 in the patent, asphere |
| 8 | -0.295 | 0.657 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | -0.664 | 0.3 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.24 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -13.698 | 4.2995E-01 | -3.4982E-01 | 7.1382E-01 | -1.2629E+00 | 1.7259E+00 | -1.1741E+00 | 2.9074E-01 |
| 3 | -21.149 | 1.3827E+01 | -2.1415E+02 | 3.3021E+03 | -3.2973E+04 | 2.0805E+05 | -6.9848E+05 | 9.3358E+05 |
| 4 | -104.01 | 1.1279E+00 | -8.7882E+00 | 1.1143E+02 | -6.6465E+02 | 4.4447E+02 | 8.8373E+03 | -2.0164E+04 |
| 5 | -55.171 | -1.0046E+01 | 7.9565E+01 | -5.1195E+02 | 2.2267E+03 | -5.9986E+03 | 8.8981E+03 | -5.4505E+03 |
| 6 | -6.6483 | -1.6826E+00 | 7.2401E+00 | -3.2011E+01 | 1.0151E+02 | -1.9014E+02 | 1.7655E+02 | -6.1788E+01 |
| 7 | -0.97475 | 5.0668E+00 | -3.5681E+01 | 1.6142E+02 | -4.6731E+02 | 8.2505E+02 | -8.1634E+02 | 3.4938E+02 |
| 8 | -3.3038 | -1.549E+00 | 6.6562E+00 | -1.3361E+01 | 1.3689E+01 | -2.5311E+01 | 4.7988E+01 | -2.8755E+01 |
| 9 | -4.2379 | -4.1328E-01 | 1.8587E+00 | -2.4766E+00 | 7.9714E-01 | 1.0163E+00 | -9.7743E-01 | 2.5158E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.216 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 51.0 deg | 1.4 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.157 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.772 leads there.
