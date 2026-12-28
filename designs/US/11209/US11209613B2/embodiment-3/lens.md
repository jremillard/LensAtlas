# Miniature camera lens, 6 elements, 3.228 mm, f/2.21

- lens: US11209613B2/embodiment-3
- source: US11209613B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.228
- f_number: 2.21
- half_field_deg: 44.97
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.228 mm at f/2.21, with a half field
of 44.97 degrees.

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
- Half field: 44.965 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.085 | air | stop in the patent, stop |
| 2 | 1.935 | 0.22 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 2.09 | 0.046 | air | 2 in the patent, asphere |
| 4 | 1.823 | 0.408 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 7.373 | 0.187 | air | 4 in the patent, asphere |
| 6 | -5.151 | 0.23 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | -4.708 | 0.305 | air | 6 in the patent, asphere |
| 8 | -3.332 | 0.406 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.903 | 0.179 | air | 8 in the patent, asphere |
| 10 | -0.768 | 0.305 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.23 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.04 | 0.87 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.12 | 0.999 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.801 | -3.0985E-02 | 1.4861E-01 | -4.4429E-02 | -1.1331E+00 | -2.1831E-01 | 8.2431E+00 | -9.6444E+00 |
| 3 | 4.7149 | 5.3559E-02 | 7.2738E-02 | -6.1507E-01 | -2.3609E-01 | 1.8904E+00 | 5.0121E+00 | -1.541E+01 |
| 4 | -0.57931 | 7.1823E-02 | 3.4198E-02 | -4.3151E-01 | -2.9249E-01 | 1.6414E+00 | 3.2663E+00 | -1.1793E+01 |
| 5 | -25.626 | -1.1121E-01 | -8.9677E-02 | -4.7407E-01 | 3.5603E-01 | 4.5738E-01 | -2.3575E+00 | 4.6237E+00 |
| 6 | 11.522 | -1.4623E-01 | -1.5575E-01 | -1.2553E-01 | -1.2418E-02 | 1.6957E-01 | 1.4951E+00 | 1.8114E+00 |
| 7 | 5.8747 | -4.8754E-02 | -6.74E-02 | 3.2982E-02 | 7.4524E-02 | 3.2796E-02 | 1.7623E-01 | 2.3123E-01 |
| 8 | -3.7886 | -1.2052E-01 | 3.2843E-02 | 1.236E-02 | -2.774E-02 | 7.8823E-04 | 9.422E-02 | -7.9858E-02 |
| 9 | 1.3515 | -1.26E-01 | 5.3214E-02 | 2.46E-02 | 6.4834E-03 | 9.0267E-03 | 6.1917E-03 | 3.499E-03 |
| 10 | -6.0956 | -4.2669E-02 | -1.3E-02 | 5.4786E-03 | -3.5489E-04 | -5.1503E-03 | -2.8014E-03 | -7.7566E-04 |
| 11 | -5.2321 | 4.401E-02 | -1.8648E-02 | -1.4185E-03 | 3.462E-04 | 2.1775E-04 | 7.5074E-05 | -1.7629E-05 |
| 12 | -7.5302 | -7.4383E-02 | 1.1186E-02 | 1.3104E-04 | -4.5706E-05 | -5.1743E-06 | -2.0455E-06 | 3.2704E-07 |
| 13 | -4.8622 | -3.9376E-02 | 6.5036E-03 | -9.5204E-04 | 5.4992E-05 | -3.2044E-07 | -6.8827E-08 | 5.2968E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.228 | mm | 0.0129 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.965 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
