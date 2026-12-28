# Miniature camera lens, 4 elements, 2.957 mm, f/2.8

- lens: US8704937B2/example-4
- source: US8704937B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.957
- f_number: 2.8
- half_field_deg: 38.88
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Optics, Inc. from the patent "Imaging optical system,
imaging device, and digital apparatus". It has 4 elements and 8 aspheric surfaces. The focal length
is 2.957 mm at f/2.8, with a half field of 38.88 degrees.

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
- Half field: 38.885 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.07 | air | stop |
| 2 | 3.358 | 0.653 | 1.5447 / 56.15 | element 1, asphere |
| 3 | -1.989 | 0.389 | air | asphere |
| 4 | -1.253 | 0.291 | 1.63469 / 23.87 | element 2, asphere |
| 5 | -4.026 | 0.248 | air | asphere |
| 6 | -52.273 | 0.75 | 1.5447 / 56.15 | element 3, asphere |
| 7 | -1.038 | 0.252 | air | asphere |
| 8 | 2.627 | 0.416 | 1.5447 / 56.15 | element 4, asphere |
| 9 | 0.788 | 1.11 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.6077 | -1.1952E-01 | -9.3187E-02 | -1.2283E-01 | -2.5081E-01 | 0 | 0 |
| 3 | 2.8526 | -1.1855E-01 | -8.6994E-02 | 2.8101E-01 | -3.2919E-01 | 0 | 0 |
| 4 | -8.4242 | -5.5746E-01 | 8.9087E-01 | -2.1025E-01 | -4.7462E-01 | 2.9481E-01 | 0 |
| 5 | -16.683 | -1.4123E-01 | 2.4849E-01 | -8.2334E-03 | -1.2869E-01 | 4.3011E-02 | 0 |
| 6 | -90 | -1.2128E-01 | 1.7167E-01 | -2.9794E-01 | 2.7435E-01 | -9.6374E-02 | 0 |
| 7 | -3.2207 | -1.4159E-01 | 2.3199E-01 | -3.1249E-01 | 2.0824E-01 | -4.7847E-02 | 0 |
| 8 | -60.102 | -1.6058E-01 | 1.946E-03 | 4.5282E-02 | -2.8771E-02 | 9.5274E-03 | -1.6555E-03 |
| 9 | -4.1253 | -1.5754E-01 | 7.9929E-02 | -3.1247E-02 | 7.8572E-03 | -1.1691E-03 | 7.6183E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.957 | mm | 0.0118 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.885 deg | 2.434 | mm | 0.0487 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
