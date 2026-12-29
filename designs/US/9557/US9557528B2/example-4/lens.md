# Miniature camera lens, 5 elements, 6.34 mm, f/1.8

- lens: US9557528B2/example-4
- source: US9557528B2
- example: Example 4, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.34
- f_number: 1.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta, Inc. from the patent "Image pickup lens and image pickup
device". It has 5 elements and 10 aspheric surfaces. The focal length is 6.34 mm at f/1.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.833.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -7.96, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 4.823 | 1.02 | 1.5447 / 56.2 | element 1, asphere |
| 3 | 22.519 | 0.1 | air | asphere |
| 4 | 26.718 | 0.5 | 1.6347 / 23.9 | element 2, asphere |
| 5 | 7.373 | 0.1 | air | asphere |
| 6 | 8.576 | 1.06 | 1.5447 / 56.2 | element 3, asphere |
| 7 | -20.787 | 0.12 | air | asphere |
| 8 | infinity | 0.54 | air | stop |
| 9 | -215.025 | 1.81 | 1.5447 / 56.2 | element 4, asphere |
| 10 | -3.552 | 0.1 | air | asphere |
| 11 | -3.125 | 0.48 | 1.6347 / 23.9 | element 5, asphere |
| 12 | -4.964 | 1.28 | air | asphere |
| 13 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 14 | infinity | 2.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.98021 | -1.355E-03 | -2.1549E-04 | -1.1299E-05 | 1.5262E-07 | 1.664E-08 |
| 3 | -47.977 | -1.0976E-03 | 1.0689E-04 | -5.6468E-07 | -1.5273E-06 | 2.4576E-08 |
| 4 | 25.389 | 2.9782E-04 | -2.0468E-04 | -1.9191E-07 | 4.278E-06 | -1.3211E-07 |
| 5 | 2.0238 | 1.055E-04 | -1.7248E-04 | 3.4116E-05 | -1.0149E-05 | 1.3595E-06 |
| 6 | 11.217 | 5.1395E-04 | 1.1592E-03 | -2.1566E-06 | -5.9504E-06 | 0 |
| 7 | -18.723 | 2.3481E-03 | 7.8826E-04 | -3.812E-05 | 4.3611E-06 | 0 |
| 9 | 50 | -3.7361E-03 | -3.9584E-04 | -5.0882E-04 | 1.756E-04 | -4.6005E-05 |
| 10 | 0.66095 | -2.2804E-03 | 4.4448E-04 | -4.0727E-05 | 7.6468E-06 | -2.5651E-06 |
| 11 | -1.1279 | 4.9302E-03 | -1.2008E-04 | 8.3824E-06 | 7.823E-08 | 8.0519E-07 |
| 12 | -5.9055 | 4.4021E-03 | -1.0967E-04 | -1.7941E-05 | 2.9445E-06 | -2.018E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.34 | mm | 0.0254 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 2.1 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, curved image surface.
- The image surface is curved (radius -7.96). The image height is half of the printed 2Y = 8 mm,
  which the patent measures as an arc along that surface.
- Field: the patent prints 4, measured as an arc along the curved image surface. The height above
  the axis is calculated with the image radius of 7.96.
