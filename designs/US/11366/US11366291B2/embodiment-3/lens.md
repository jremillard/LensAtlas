# Miniature camera lens, 3 elements, 1.692 mm, f/2.44

- lens: US11366291B2/embodiment-3
- source: US11366291B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.692
- f_number: 2.44
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 3 elements and 6 aspheric surfaces. The focal length is 1.692 mm at f/2.44, with a half field
of 38.1 degrees.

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
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.026 | air | stop in the patent, stop |
| 2 | 1.04 | 0.482 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -2.083 | 0.267 | air | 2 in the patent, asphere |
| 4 | -0.59 | 0.229 | 1.686 / 31.05 | 3 in the patent, element 2, asphere |
| 5 | -2.071 | 0.186 | air | 4 in the patent, asphere |
| 6 | 0.656 | 0.592 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 1.502 | 0.3 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 | 7 in the patent |
| 9 | infinity | 0.138 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.025924 | -3.2266E-01 | 2.1458E-01 | -3.3839E+01 | 2.4403E+02 | 2.9359E+03 | -8.3092E+04 | 7.4057E+05 |
| 3 | 9.7986 | -6.7624E-01 | -1.7857E+01 | 4.5551E+02 | -7.6121E+03 | 8.0986E+04 | -5.4591E+05 | 2.2567E+06 |
| 4 | 0.11468 | -2.7591E+00 | 3.2334E+01 | -4.2309E+02 | 4.684E+03 | -2.3478E+04 | 2.892E+04 | 1.8685E+05 |
| 5 | -2.2679 | -4.2336E+00 | 4.0254E+01 | -3.8836E+02 | 3.1806E+03 | -1.775E+04 | 6.7647E+04 | -1.6897E+05 |
| 6 | -9.7471 | 5.4517E-01 | -6.6939E+00 | 2.5968E+01 | -5.8484E+01 | 8.4467E+01 | -7.9164E+01 | 4.6442E+01 |
| 7 | -0.65132 | 3.8043E-01 | -3.1079E+00 | 7.0375E+00 | -9.0677E+00 | 7.3174E+00 | -3.7438E+00 | 1.1742E+00 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -3.0745E+06 | 4.9146E+06 |
| 3 | -5.2224E+06 | 5.1742E+06 |
| 4 | -7.4816E+05 | 8.092E+05 |
| 5 | 2.459E+05 | -1.5627E+05 |
| 6 | -1.5443E+01 | 2.2137E+00 |
| 7 | -2.0506E-01 | 1.5194E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.692 | mm | 0.00677 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.1 deg | 1.75 | mm | 0.035 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
