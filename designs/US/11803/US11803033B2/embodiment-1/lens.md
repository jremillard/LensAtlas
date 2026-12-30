# Wide-angle lens, 5 elements, 2.135 mm, f/2.25

- lens: US11803033B2/embodiment-1
- source: US11803033B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.135
- f_number: 2.25
- half_field_deg: 59.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.135 mm at f/2.25, with a half field
of 59.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.596 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.923 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.923 | air | printed place of the stop |
| 2 | -6.27 | 0.327 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 10.435 | 0.609 | air | 2 in the patent, asphere |
| 4 | 3.197 | 0.651 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -4.346 | 0.174 | air | 4 in the patent, asphere |
| 6 | 2.65 | 0.231 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | 2.459 | 0.133 | air | 6 in the patent, asphere |
| 8 | -7.36 | 1.08 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -0.947 | 0.097 | air | 8 in the patent, asphere |
| 10 | 2.873 | 0.717 | 1.6701 / 19.39 | 9 in the patent, element 5, asphere |
| 11 | 0.929 | 0.488 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.396 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 15.679 | 3.3535E-01 | -3.5255E-01 | 4.2214E-01 | -3.3824E-01 | 6.4943E-02 | 1.6835E-01 | -1.7693E-01 |
| 3 | -62.628 | 3.3991E-01 | 9.4364E-01 | -8.042E+00 | 3.2372E+01 | -7.9036E+01 | 1.2092E+02 | -1.1247E+02 |
| 4 | -9.4953 | 2.6528E-01 | -6.8222E+00 | 9.8712E+01 | -8.7713E+02 | 4.8644E+03 | -1.6942E+04 | 3.5847E+04 |
| 5 | 15.231 | -8.7533E-02 | -2.8214E+00 | 2.7033E+01 | -1.4875E+02 | 5.0165E+02 | -1.0696E+03 | 1.4042E+03 |
| 6 | -60.16 | 4.9281E-02 | -1.8583E+00 | 5.2057E+00 | -7.4473E+00 | 3.6254E+00 | -5.8858E-01 | 6.437E+00 |
| 7 | -21.524 | 3.0462E-01 | -2.305E+00 | 6.7327E+00 | -1.1948E+01 | 1.3953E+01 | -1.1075E+01 | 5.9194E+00 |
| 8 | 11.382 | 3.8403E-01 | -1.1277E+00 | 1.7069E+00 | -7.8527E-01 | -1.0747E+00 | 1.7822E+00 | -1.0728E+00 |
| 9 | -1.9436 | -1.2917E-02 | -1.1493E-01 | 8.6616E-03 | 5.1052E-01 | -1.097E+00 | 1.1101E+00 | -5.9324E-01 |
| 10 | -51.85 | 3.278E-02 | -6.6413E-01 | 1.3357E+00 | -1.5885E+00 | 1.1985E+00 | -5.7937E-01 | 1.7301E-01 |
| 11 | -3.3147 | -2.474E-01 | 2.2304E-01 | -1.4496E-01 | 6.4757E-02 | -1.9743E-02 | 4.0088E-03 | -5.1672E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 7.1664E-02 | -1.0886E-02 |
| 3 | 5.758E+01 | -1.2374E+01 |
| 4 | -4.1992E+04 | 2.0852E+04 |
| 5 | -1.0369E+03 | 3.2933E+02 |
| 6 | -9.7696E+00 | 4.0536E+00 |
| 7 | -1.9318E+00 | 2.8498E-01 |
| 8 | 2.9916E-01 | -3.2105E-02 |
| 9 | 1.6028E-01 | -1.7178E-02 |
| 10 | -2.8809E-02 | 2.0311E-03 |
| 11 | 3.8113E-05 | -1.2198E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.135 | mm | 0.00854 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 59.7 deg | 2.94 | mm | 0.0588 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.596 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.923 leads there.
