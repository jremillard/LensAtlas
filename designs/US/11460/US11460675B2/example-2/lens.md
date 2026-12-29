# Miniature camera lens, 8 elements, 6.69 mm, f/2

- lens: US11460675B2/example-2
- source: US11460675B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.69
- f_number: 2
- half_field_deg: 40.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 8
elements and 16 aspheric surfaces. The focal length is 6.69 mm at f/2, with a half field of 40.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.655 | air |  |
| 2 | 2.585 | 0.827 | 1.5445 / 56.4 | element 1, asphere |
| 3 | 5.434 | 0.022 | air | asphere |
| 4 | 3.495 | 0.191 | 1.6707 / 19.2 | element 2, asphere |
| 5 | 2.775 | 0.125 | air | asphere |
| 6 | 5.143 | 0.513 | 1.5445 / 56.4 | element 3, asphere |
| 7 | 9.392 | 0.482 | air | asphere |
| 8 | 103.655 | 0.364 | 1.5445 / 56.4 | element 4, asphere |
| 9 | -121.714 | 0.419 | air | asphere |
| 10 | -9.853 | 0.26 | 1.6707 / 19.2 | element 5, asphere |
| 11 | -19.471 | 0.411 | air | asphere |
| 12 | -7.766 | 0.49 | 1.5348 / 55.7 | element 6, asphere |
| 13 | -6.933 | 0.079 | air | asphere |
| 14 | 2.628 | 0.563 | 1.5348 / 55.7 | element 7, asphere |
| 15 | 4.155 | 1.149 | air | asphere |
| 16 | 4.228 | 0.519 | 1.5348 / 55.7 | element 8, asphere |
| 17 | 1.997 | 0.4 | air | asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.751 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.6055 | 3.707E-03 | 4.939E-03 | -1.378E-04 | -6.307E-03 | 8.227E-03 | -4.96E-03 | 1.616E-03 |
| 3 | 0 | -2.657E-02 | 4.692E-02 | -3.56E-02 | 8.792E-03 | 8.27E-03 | -8.509E-03 | 3.506E-03 |
| 4 | -2.21 | -4.833E-02 | 5.141E-02 | -4.288E-02 | 1.431E-02 | 6.598E-03 | -8.405E-03 | 3.496E-03 |
| 5 | -2.127 | -1.1E-02 | 1.224E-02 | -3.182E-02 | 5.815E-02 | -6.385E-02 | 4.277E-02 | -1.696E-02 |
| 6 | 0 | 1.704E-02 | -1.715E-02 | 3.027E-02 | -2.228E-02 | 3.25E-03 | 6.584E-03 | -4.789E-03 |
| 7 | 0 | -6.58E-03 | 2.696E-02 | -5.781E-02 | 7.272E-02 | -5.156E-02 | 1.905E-02 | -2.154E-03 |
| 8 | 0 | -3.435E-02 | 4.811E-03 | -1.34E-02 | 1.362E-02 | -9.216E-03 | 1.266E-03 | 2.1E-03 |
| 9 | 0 | -4.149E-02 | 1.581E-02 | -1.153E-02 | -6.7E-03 | 1.908E-02 | -1.663E-02 | 7.505E-03 |
| 10 | 0 | -1.03E-01 | 4.816E-02 | -1.936E-02 | -1.15E-03 | 7.022E-03 | -3.996E-03 | 1.01E-03 |
| 11 | 0 | -9.36E-02 | 5.02E-02 | -2.636E-02 | 4.923E-03 | 3.369E-03 | -2.486E-03 | 6.969E-04 |
| 12 | 0 | 4.68E-02 | 8.131E-04 | -1.411E-02 | 8.019E-03 | -2.637E-03 | 5.729E-04 | -8.153E-05 |
| 13 | 0 | 1.339E-02 | 1.446E-02 | -9.965E-03 | 2.445E-03 | -2.294E-04 | -1.666E-05 | 6.11E-06 |
| 14 | -1.836 | -3.024E-02 | 1.073E-02 | -6.608E-03 | 2.215E-03 | -4.587E-04 | 5.899E-05 | -4.487E-06 |
| 15 | 0 | -5.719E-03 | -2.19E-03 | -1.52E-03 | 7.356E-04 | -1.544E-04 | 1.813E-05 | -1.209E-06 |
| 16 | -1.992 | -1.008E-01 | 3.104E-02 | -7.601E-03 | 1.256E-03 | -1.31E-04 | 8.55E-06 | -3.398E-07 |
| 17 | -6.003 | -4.582E-02 | 1.247E-02 | -2.671E-03 | 3.714E-04 | -3.271E-05 | 1.819E-06 | -6.214E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -2.732E-04 | 1.862E-05 |
| 3 | -7.266E-04 | 6.152E-05 |
| 4 | -6.994E-04 | 5.696E-05 |
| 5 | 3.637E-03 | -3.21E-04 |
| 6 | 1.32E-03 | -1.315E-04 |
| 7 | -6.645E-04 | 1.674E-04 |
| 8 | -1.176E-03 | 1.905E-04 |
| 9 | -1.75E-03 | 1.674E-04 |
| 10 | -1.018E-04 | 4.444E-07 |
| 11 | -9.276E-05 | 4.88E-06 |
| 12 | 6.783E-06 | -2.44E-07 |
| 13 | -5.5E-07 | 1.74E-08 |
| 14 | 1.837E-07 | -3.121E-09 |
| 15 | 4.267E-08 | -6.211E-10 |
| 16 | 7.545E-09 | -7.197E-11 |
| 17 | 1.195E-09 | -9.982E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.69 | mm | 0.0268 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.9 deg | 5.8 | mm | 0.116 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 3.72013): the printed height is that without distortion.
