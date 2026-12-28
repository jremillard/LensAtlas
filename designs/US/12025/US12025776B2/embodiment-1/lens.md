# Miniature camera lens, 5 elements, 3.596 mm, f/2.05

- lens: US12025776B2/embodiment-1
- source: US12025776B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.596
- f_number: 2.05
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.596 mm at f/2.05, with a half field
of 38.6 degrees.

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
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.296 | air | stop in the patent, stop |
| 2 | 1.335 | 0.621 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 19.942 | 0.04 | air | 2 in the patent, asphere |
| 4 | 25.84 | 0.242 | 1.6504 / 21.51 | 3 in the patent, element 2, asphere |
| 5 | 3.23 | 0.355 | air | 4 in the patent, asphere |
| 6 | 76.313 | 0.3 | 1.6504 / 21.51 | 5 in the patent, element 3, asphere |
| 7 | 39.087 | 0.258 | air | 6 in the patent, asphere |
| 8 | -3.032 | 0.535 | 1.5439 / 55.95 | 7 in the patent, element 4, asphere |
| 9 | -1.52 | 0.167 | air | 8 in the patent, asphere |
| 10 | 2.926 | 0.637 | 1.5348 / 56 | 9 in the patent, element 5, asphere |
| 11 | 1.126 | 0.5 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.381 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.28757 | -4.0078E-02 | 2.4497E-01 | -1.215E+00 | 3.2613E+00 | -5.0375E+00 | 4.1214E+00 | -1.4138E+00 |
| 3 | -57.005 | -6.9638E-02 | 1.8974E-01 | -1.3682E-01 | -2.2126E-01 | 3.4524E-01 | -1.401E-01 | -4.3941E-02 |
| 4 | 83.304 | -8.1533E-02 | 3.3105E-01 | -3.3221E-01 | -2.3179E-01 | 1.0643E+00 | -1.2359E+00 | 5.3486E-01 |
| 5 | 7 | -1.6474E-02 | -1.4336E-02 | 1.1425E+00 | -4.8978E+00 | 1.0742E+01 | -1.1933E+01 | 5.4588E+00 |
| 6 | -99 | -1.4717E-01 | -2.6788E-01 | 2.3204E-02 | 2.6204E+00 | -8.1612E+00 | 1.0427E+01 | -4.9323E+00 |
| 7 | -97.843 | -2.688E-03 | -6.3752E-01 | 1.479E+00 | -2.1592E+00 | 1.839E+00 | -7.117E-01 | 8.9038E-02 |
| 8 | -91.231 | -1.3193E-02 | -3.0771E-02 | 1.5619E-03 | -9.4375E-03 | 1.7109E-02 | -5.0512E-03 | 7.5525E-06 |
| 9 | -2.3042 | 2.5491E-03 | -8.704E-02 | 2.8317E-01 | -2.5002E-01 | 1.0254E-01 | -2.0574E-02 | 1.6151E-03 |
| 10 | -24.247 | -3.9309E-01 | 3.1114E-01 | -1.3804E-01 | 4.1201E-02 | -8.2034E-03 | 9.7082E-04 | -5.0843E-05 |
| 11 | -5.8675 | -1.7198E-01 | 1.1449E-01 | -5.4733E-02 | 1.6869E-02 | -3.2411E-03 | 3.4613E-04 | -1.5367E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.596 | mm | 0.0144 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.6 deg | 2.934 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
