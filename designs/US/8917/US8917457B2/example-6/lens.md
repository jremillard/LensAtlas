# Miniature camera lens, 6 elements, 4.677 mm, f/2

- lens: US8917457B2/example-6
- source: US8917457B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.677
- f_number: 2
- half_field_deg: 37.58
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Imaging lens,
imaging optical device, and digital equipment". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.677 mm at f/2, with a half field of 37.58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.583 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.612 | 0.303 | 1.5447 / 56.15 | element 1, asphere |
| 2 | -8.227 | 0.223 | air | asphere |
| 3 | 4.988 | 0.406 | 1.5447 / 56.15 | element 2, asphere |
| 4 | -73.606 | 0.035 | air | asphere |
| 5 | infinity | 0.02 | air | stop |
| 6 | 2.105 | 0.14 | 1.632 / 23.41 | element 3, asphere |
| 7 | 1.333 | 0.952 | air | asphere |
| 8 | 60.032 | 0.26 | 1.5447 / 56.15 | element 4, asphere |
| 9 | -15.762 | 0.231 | air | asphere |
| 10 | -6.416 | 1.095 | 1.5447 / 56.15 | element 5, asphere |
| 11 | -1.723 | 1.079 | air | asphere |
| 12 | -1.639 | 0.1 | 1.5447 / 56.15 | element 6, asphere |
| 13 | 116.008 | 0.751 | air | asphere |
| 14 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.104 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -20.204 | -3.4955E-02 | 5.2263E-03 | 3.0448E-03 | -3.3055E-05 | 3.214E-05 | -1.5426E-05 | 0 |
| 2 | 7.6847 | 5.0785E-03 | 3.9891E-03 | -1.0573E-03 | 1.2837E-03 | 2.1157E-04 | -9.3954E-05 | 0 |
| 3 | 13.756 | 9.3328E-02 | -2.9089E-02 | 1.5944E-03 | 7.7804E-03 | -6.8442E-03 | 2.5451E-03 | 0 |
| 4 | -21.318 | 6.5374E-02 | -6.1064E-02 | 7.2735E-03 | 3.4357E-02 | -2.5005E-02 | 6.2994E-03 | 0 |
| 6 | -17.394 | -7.8919E-02 | 6.692E-02 | -5.4565E-02 | 4.3076E-02 | -1.088E-02 | -3.1093E-03 | 0 |
| 7 | -7.0055 | -1.7975E-02 | 5.5494E-02 | -1.9592E-02 | -1.1186E-03 | 2.3168E-02 | -1.8732E-02 | 4.7701E-03 |
| 8 | -8202000000000000 | -1.02E-01 | 2.4898E-02 | -4.0603E-02 | -2.8391E-03 | 6.1862E-03 | 8.1062E-04 | 0 |
| 9 | 30 | -1.1381E-01 | 6.5209E-02 | -4.2908E-02 | 5.6053E-04 | 8.2644E-03 | -1.7757E-03 | 0 |
| 10 | 4.256 | -5.4578E-02 | 4.1312E-02 | -4.2704E-03 | -2.6592E-03 | 8.8542E-04 | -8.4898E-05 | 0 |
| 11 | -2.9915 | -5.5756E-02 | 1.4431E-02 | -3.4527E-03 | 8.5973E-04 | 2.3008E-05 | -2.2992E-05 | 0 |
| 12 | -2.5186 | -2.823E-02 | 2.5011E-03 | 7.2549E-04 | -2.6539E-04 | 2.9068E-05 | -4.7175E-07 | 0 |
| 13 | 625.55 | -1.8424E-02 | 7.5664E-04 | 5.1508E-05 | -1.3058E-05 | -1.3096E-06 | 2.3072E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.677 | mm | 0.0187 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.953 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.583 deg | 3.658 | mm | 0.0732 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
