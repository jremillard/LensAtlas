# Miniature camera lens, 6 elements, 6.445 mm, f/2.6

- lens: US11435556B2/table-9
- source: US11435556B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.445
- f_number: 2.6
- half_field_deg: 22.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 6.445 mm at f/2.6, with a half field of
22.55 degrees.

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
- Half field: 22.555 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.532 | air | stop in the patent, stop |
| 2 | 1.667 | 0.501 | 1.5831 / 59.38 | 1 in the patent, element 1, asphere |
| 3 | 11.373 | 0.062 | air | 2 in the patent, asphere |
| 4 | 5.875 | 0.647 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 8.827 | 0.104 | air | 4 in the patent, asphere |
| 6 | -10.95 | 0.23 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | 6.737 | 0.247 | air | 6 in the patent, asphere |
| 8 | 164.784 | 0.23 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | 4.053 | 1.273 | air | 8 in the patent, asphere |
| 10 | -7.292 | 0.463 | 1.661 / 20.53 | 9 in the patent, element 5, asphere |
| 11 | -4.466 | 0.731 | air | 10 in the patent, asphere |
| 12 | -2.527 | 0.478 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | -9.616 | 0.392 | air | 12 in the patent, asphere |
| 14 | infinity | 0.2 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.127 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.71581 | -1.4422E-02 | 5.2541E-02 | -4.4947E-02 | 4.0386E-02 | -3.8222E-03 | -9.8095E-03 | 2.2113E-03 |
| 3 | 82.74 | -1.5676E-02 | 1.846E-01 | -1.9257E-02 | -1.2666E-02 | 6.9348E-03 | -3.746E-02 | 1.4691E-02 |
| 4 | -18.567 | 3.9552E-02 | 1.4291E-01 | 1.2013E-01 | -1.532E-01 | -6.0609E-02 | 1.2618E-01 | -4.4371E-02 |
| 5 | -90.022 | -1.6279E-01 | 1.9977E-01 | 4.8315E-02 | -1.3522E-01 | -5.2775E-02 | 1.0458E-01 | -3.3008E-02 |
| 6 | -80.821 | -1.1281E-01 | 3.9557E-01 | -1.6843E-01 | -1.9728E-01 | 1.6035E-01 | -4.8726E-02 | 1.0887E-02 |
| 7 | -460.01 | 1.9224E-01 | 1.0134E-02 | 2.4312E-01 | 3.0386E-01 | -2.2234E+00 | 3.8819E+00 | -2.3887E+00 |
| 8 | 89.984 | -8.7625E-02 | -2.0756E-01 | 1.1995E+00 | -2.4937E+00 | 2.3274E+00 | -1.4995E-01 | -9.7369E-01 |
| 9 | -40.95 | 2.098E-02 | 4.8476E-02 | -2.0875E-01 | 6.3219E-01 | -8.7349E-01 | 4.8579E-01 | -8.1883E-02 |
| 10 | 8.3354 | -2.2919E-02 | -1.705E-02 | 5.1475E-03 | -3.0689E-03 | 7.6554E-04 | -4.2767E-05 | 7.5656E-05 |
| 11 | -31.671 | -6.8832E-02 | 1.3403E-02 | -1.0071E-02 | 2.9568E-03 | -1.696E-04 | -2.6894E-04 | 9.1872E-05 |
| 12 | -0.52803 | -9.3346E-02 | 4.6082E-02 | -7.0397E-03 | -6.7829E-04 | 4.3397E-04 | -5.2808E-05 | 1.6581E-06 |
| 13 | 5.097 | -1.4018E-01 | 5.8151E-02 | -1.161E-02 | 5.2355E-04 | 2.6586E-04 | -6.5589E-05 | 5.1825E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.445 | mm | 0.0258 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.555 deg | 2.629 | mm | 0.0526 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
