# Wide-angle lens, 6 elements, 2.88 mm, f/2.53

- lens: US11209612B2/embodiment-3
- source: US11209612B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2.53
- half_field_deg: 48.47
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 2.88 mm at f/2.53, with a half field of 48.47
degrees.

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
- Half field: 48.465 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 5.597 | 0.22 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 9.127 | 0.103 | air | 2 in the patent, asphere |
| 4 | -2.787 | 0.507 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -1.791 | 0.03 | air | 4 in the patent, asphere |
| 6 | 1.559 | 0.333 | 1.615 / 25.92 | 5 in the patent, element 3, asphere |
| 7 | 1.678 | 0.448 | air | 6 in the patent, asphere |
| 8 | -8.86 | 0.512 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.624 | 0.126 | air | 8 in the patent, asphere |
| 10 | -0.741 | 0.418 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.371 | 0.1 | air | 10 in the patent, asphere |
| 12 | 0.851 | 0.56 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 0.972 | 1.185 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.5635E-03 | -1.4699E-02 | -8.1147E-01 | 6.6669E-01 | 3.5297E+00 | -1.0383E+01 | 1.291E+01 |
| 3 | 0 | 1.9269E-01 | -1.2632E-01 | -1.085E+00 | 1.3574E-01 | 1.3985E+00 | 1.0036E+00 | 1.6328E+01 |
| 4 | -13.636 | 2.0301E-01 | -4.1491E-01 | 2.1147E-02 | 1.0258E+00 | -2.4802E+00 | -2.0382E+01 | 6.7472E+01 |
| 5 | -0.17693 | -1.0032E-01 | 1.1798E-01 | -2.4106E-01 | 6.6393E-01 | -6.3096E-01 | -9.0177E-01 | 2.5258E+00 |
| 6 | -6.7074 | -5.7161E-02 | -1.1036E-01 | 1.504E-01 | -1.3649E-01 | -4.3E-02 | 2.1786E-01 | -1.0663E-01 |
| 7 | -2.9442 | -6.4132E-02 | -1.2263E-01 | 5.4798E-02 | -9.7592E-02 | 2.9217E-01 | -4.0987E-01 | 1.8435E-01 |
| 8 | 0 | -7.2905E-02 | 9.0602E-02 | 1.6804E-02 | -4.6615E-02 | -2.4941E-02 | 3.6015E-02 | -4.5834E-03 |
| 9 | 0.83003 | -5.818E-02 | 1.0003E-01 | 2.3715E-02 | -1.0028E-02 | -5.2081E-05 | -7.7443E-03 | 1.7335E-02 |
| 10 | -4.483 | 3.1456E-02 | 6.7329E-03 | -5.1697E-03 | -4.8014E-03 | -4.3744E-03 | 6.3948E-03 | -2.2702E-03 |
| 11 | -6.628 | 4.8547E-02 | -1.9786E-05 | 1.4367E-03 | -7.6209E-04 | -2.0085E-04 | 6.557E-05 | -5.1749E-06 |
| 12 | -2.7825 | -6.2913E-02 | 4.8102E-03 | 2.0333E-04 | -1.4871E-06 | 4.7918E-07 | -1.8461E-07 | -2.1825E-08 |
| 13 | -2.4355 | -5.9007E-02 | 7.5106E-03 | -5.0853E-04 | 3.949E-06 | -4.8066E-07 | -1.739E-08 | 1.9424E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 48.465 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
