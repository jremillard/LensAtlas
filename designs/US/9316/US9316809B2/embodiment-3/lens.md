# Miniature camera lens, 4 elements, 1.97 mm, f/2.06

- lens: US9316809B2/embodiment-3
- source: US9316809B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.97
- f_number: 2.06
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
imaging device and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
1.97 mm at f/2.06, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.159 | air | stop |
| 2 | 0.749 | 0.407 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.126 | 0.154 | air | asphere |
| 4 | -2.745 | 0.2 | 1.64 / 23.3 | element 2, asphere |
| 5 | -2.764 | 0.279 | air | asphere |
| 6 | -2.297 | 0.2 | 1.64 / 23.3 | element 3, asphere |
| 7 | 200 | 0.03 | air | asphere |
| 8 | 0.627 | 0.324 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.653 | 0.3 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.208 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1604 | 2.0512E-01 | 3.1554E+00 | -3.475E+01 | 2.0912E+02 | -6.1663E+02 | 6.6593E+02 | 0 |
| 3 | -88.051 | 1.1127E+00 | -1.6458E+01 | 1.6145E+02 | -1.1983E+03 | 4.554E+03 | -6.9693E+03 | 0 |
| 4 | -12.113 | -5.2386E-01 | -1.2974E+01 | 1.6586E+02 | -1.4235E+03 | 6.3032E+03 | -1.0416E+04 | 0 |
| 5 | -19.752 | -1.0364E-01 | -9.0172E+00 | 8.2146E+01 | -4.1782E+02 | 1.2232E+03 | -1.0666E+03 | 0 |
| 6 | -90 | 2.064E+00 | -2.2975E+01 | 1.6858E+02 | -9.4157E+02 | 3.1679E+03 | -5.8363E+03 | 4.437E+03 |
| 7 | -1 | -8.5491E-01 | 1.0362E+01 | -5.7626E+01 | 1.6212E+02 | -2.6463E+02 | 2.3707E+02 | -8.9033E+01 |
| 8 | -8.8175 | -2.0545E+00 | 5.0252E+00 | -9.0422E+00 | 1.2686E+01 | -1.1561E+01 | 5.8056E+00 | -1.2132E+00 |
| 9 | -1.6809 | -2.415E+00 | 6.1339E+00 | -1.1769E+01 | 1.4806E+01 | -1.1158E+01 | 4.5205E+00 | -7.5262E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.97 | mm | 0.00788 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.93 | mm | 0.0154 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 198.9 | mm | 1.59 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.55 | mm | 0.0284 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.38 | mm | 0.043 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated 200.766): nearly powerless element (f2 198.90);
  rounded table values give 200.8.
