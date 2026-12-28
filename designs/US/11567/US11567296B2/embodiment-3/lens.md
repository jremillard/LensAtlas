# Miniature camera lens, 4 elements, 2.683 mm, f/2.01

- lens: US11567296B2/embodiment-3
- source: US11567296B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.683
- f_number: 2.01
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.683 mm at f/2.01, with a half field of
39.9 degrees.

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
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.135 | air | stop in the patent, stop |
| 2 | 1.367 | 0.554 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 5.877 | 0.395 | air | 2 in the patent, asphere |
| 4 | -4.972 | 0.329 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 8.427 | 0.1 | air | 4 in the patent, asphere |
| 6 | -8.509 | 0.811 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -0.688 | 0.06 | air | 6 in the patent, asphere |
| 8 | 3.088 | 0.413 | 1.5346 / 55.69 | 7 in the patent, element 4, asphere |
| 9 | 0.615 | 0.375 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.523 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.0409 | 9.6256E-02 | 3.0749E-01 | -1.69E+00 | 6.1703E+00 | -1.9161E+01 | 3.5489E+01 | -2.6619E+01 |
| 3 | 37.713 | -1.4642E-01 | 3.6009E-01 | -2.7363E+00 | 9.3108E+00 | -2.1217E+01 | 2.6666E+01 | -1.4389E+01 |
| 4 | 39.85 | -3.6081E-01 | 1.0537E-01 | -1.7065E+00 | 1.0564E+01 | -3.1648E+01 | 4.4795E+01 | -2.2502E+01 |
| 5 | -258.92 | -2.8975E-01 | 3.9285E-01 | -7.2105E-01 | 1.5405E+00 | -2.8428E+00 | 2.972E+00 | -1.1036E+00 |
| 6 | 44.701 | -2.2829E-02 | -2.4956E-02 | 5.1726E-01 | -1.0965E+00 | 1.0999E+00 | -5.7376E-01 | 1.2778E-01 |
| 7 | -3.9488 | -4.1008E-01 | 1.006E+00 | -1.9422E+00 | 2.4824E+00 | -1.7017E+00 | 5.7335E-01 | -7.5131E-02 |
| 8 | -141.22 | -1.3736E-01 | -7.6177E-03 | 9.1477E-02 | -5.6685E-02 | 1.6041E-02 | -2.203E-03 | 1.1183E-04 |
| 9 | -4.9791 | -1.6565E-01 | 1.2421E-01 | -7.4134E-02 | 3.0432E-02 | -7.9012E-03 | 1.1581E-03 | -7.2234E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.683 | mm | 0.0107 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.9 deg | 2.297 | mm | 0.0459 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
- The A6 of R8 is printed garbled as .sup. 1.242IE-01 and is read as 0.12421.
