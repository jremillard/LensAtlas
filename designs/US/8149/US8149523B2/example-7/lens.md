# Miniature camera lens, 4 elements, 3.94 mm, f/2.88

- lens: US8149523B2/example-7
- source: US8149523B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.94
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length
is 3.94 mm at f/2.88.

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
| 1 | infinity | 0 | air | stop |
| 2 | 2.008 | 0.558 | 1.4974 / 81.2 | element 1, asphere |
| 3 | 21.721 | 0.163 | air | asphere |
| 4 | 2.27 | 0.35 | 1.9227 / 18.9 | element 2, asphere |
| 5 | 1.677 | 0.746 | air | asphere |
| 6 | -21.391 | 0.902 | 1.5305 / 55.7 | element 3, asphere |
| 7 | -1.813 | 0.533 | air | asphere |
| 8 | 2.343 | 0.466 | 1.5305 / 55.7 | element 4, asphere |
| 9 | 1.016 | 0.55 | air | asphere |
| 10 | infinity | 0.145 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.439041 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.093391 | -1.0323E-03 | -1.2351E-02 | 2.6007E-02 | -2.2452E-02 | 0 |
| 3 | -30 | -5.7819E-02 | 8.0889E-02 | -1.2372E-02 | -3.1942E-02 | 1.112E-02 |
| 4 | -5.222 | -2.2586E-02 | 2.6655E-02 | 3.7551E-02 | -2.6833E-02 | 0 |
| 5 | -1.9102 | -1.0494E-02 | 1.8284E-02 | 1.4111E-02 | 3.0821E-02 | -2.7893E-02 |
| 6 | -30 | -2.6855E-03 | 2.5176E-02 | -2.4321E-02 | 1.0912E-02 | -1.676E-03 |
| 7 | -0.59368 | 1.9394E-02 | 1.4763E-02 | -3.2041E-03 | 1.8591E-03 | -4.0152E-04 |
| 8 | -30 | -1.3194E-01 | 4.542E-02 | -6.3441E-03 | 3.9685E-04 | -8.4042E-06 |
| 9 | -5.3652 | -6.2261E-02 | 1.5885E-02 | -2.928E-03 | 3.2219E-04 | -1.4313E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.94 | mm | 0.0158 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.44 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Image height 2.835 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
