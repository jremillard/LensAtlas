# Miniature camera lens, 5 elements, 3.7 mm, f/2.4

- lens: US9036275B2/example-5
- source: US9036275B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 2.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KONICA MINOLTA, INC. from the patent "Image optical system, imaging
device, and digital apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 3.7
mm at f/2.4.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop |
| 2 | 1.444 | 0.6 | 1.5447 / 56.2 | element 1, asphere |
| 3 | -33.128 | 0.05 | air | asphere |
| 4 | 1000 | 0.27 | 1.6347 / 23.9 | element 2, asphere |
| 5 | 2.861 | 0.35 | air | asphere |
| 6 | 3.381 | 0.32 | 1.6347 / 23.9 | element 3, asphere |
| 7 | 3.678 | 0.43 | air | asphere |
| 8 | -8.888 | 0.68 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -1.052 | 0.25 | air | asphere |
| 10 | -1.55 | 0.45 | 1.5305 / 55.7 | element 5, asphere |
| 11 | 2.261 | 0.27 | air | asphere |
| 12 | infinity | 0.25 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.384521 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.2336 | -5.8296E-03 | -1.5568E-02 | -5.3262E-02 | 2.7031E-02 | 1.58E-02 | -1.3195E-01 |
| 3 | 30 | -1.8033E-02 | -9.6272E-02 | 4.0108E-02 | -6.0566E-02 | -6.6827E-02 | 5.7149E-02 |
| 4 | -30 | 2.7444E-02 | 6.8808E-02 | -1.2217E-01 | 4.1291E-02 | 1.0017E-01 | -3.6176E-02 |
| 5 | -10.854 | 9.3983E-02 | 9.8346E-02 | -9.4782E-03 | -2.0367E-02 | 1.3818E-02 | 8.9429E-02 |
| 6 | -4.4397 | -1.7471E-01 | 4.424E-02 | 3.9542E-03 | -4.3578E-02 | 7.2269E-02 | -5.7181E-02 |
| 7 | -30 | -6.702E-02 | -3.8314E-02 | 2.0066E-02 | 1.7593E-02 | 9.6421E-04 | -4.8787E-03 |
| 8 | 27.167 | -1.7867E-02 | 3.8188E-02 | -3.8526E-02 | -2.5044E-03 | 1.1129E-02 | -2.3688E-03 |
| 9 | -2.6802 | 2.8685E-03 | 5.6504E-02 | -2.2208E-02 | -9.705E-04 | 1.4248E-03 | -1.203E-04 |
| 10 | -5.5671 | -5.4517E-02 | 1.8813E-02 | 3.6265E-04 | -4.2331E-04 | -7.0959E-06 | 5.3942E-06 |
| 11 | -13.811 | -6.4541E-02 | 1.862E-02 | -4.396E-03 | 3.9423E-04 | -1.2357E-05 | 1.479E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 2.855 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
