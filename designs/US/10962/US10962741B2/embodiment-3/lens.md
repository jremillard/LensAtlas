# Miniature camera lens, 6 elements, 3.663 mm, f/2.08

- lens: US10962741B2/embodiment-3
- source: US10962741B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.663
- f_number: 2.08
- half_field_deg: 38.69
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.663 mm at f/2.08, with a half field
of 38.69 degrees.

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
- Half field: 38.685 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.84 | 0.215 | 1.9591 / 17.47 | 1 in the patent, element 1, asphere |
| 3 | 1.438 | 0.035 | air | 2 in the patent, asphere |
| 4 | 1.49 | 0.515 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 4.807 | 0.099 | air | 4 in the patent, asphere |
| 6 | 1.85 | 0.239 | 1.603 / 65.44 | 5 in the patent, element 3, asphere |
| 7 | 2.767 | 0.434 | air | 6 in the patent, asphere |
| 8 | -3.855 | 0.337 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -2.362 | 0.356 | air | 8 in the patent, asphere |
| 10 | -0.875 | 0.253 | 1.6613 / 20.37 | 9 in the patent, element 5, asphere |
| 11 | -1.089 | 0.035 | air | 10 in the patent, asphere |
| 12 | 1.863 | 1.046 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.362 | 0.826 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.3608 | -1.017E-01 | 5.0427E-02 | -6.6028E-02 | -8.2144E-03 | 2.3162E-02 | 7.2009E-02 | -6.3897E-02 |
| 3 | -2.2371 | -1.3068E-01 | 1.834E-01 | -9.5951E-02 | -2.9742E-01 | 2.0268E-01 | 5.0769E-01 | -4.4459E-01 |
| 4 | 1.0998 | -2.1063E-01 | 2.6209E-01 | -2.6759E-01 | -1.9551E-01 | 2.0449E-01 | 2.7548E-01 | -2.6856E-01 |
| 5 | -120 | -1.3189E-01 | 4.1579E-02 | -1.1474E-02 | -3.173E-03 | -4.6608E-02 | -1.1492E-01 | 2.2023E-01 |
| 6 | -3.7055 | -1.9207E-01 | 1.3371E-02 | -5.9417E-02 | 5.1814E-02 | -3.2978E-03 | -5.3917E-02 | 1.1513E-01 |
| 7 | 0.47219 | -6.8837E-02 | -1.5373E-01 | 5.0756E-02 | 8.3424E-02 | -8.0934E-02 | -1.0009E-01 | 8.6244E-02 |
| 8 | 0 | -2.1699E-01 | 1.3993E-02 | -1.1594E-01 | -4.5485E-02 | 4.9554E-02 | 8.508E-02 | -5.0143E-02 |
| 9 | 3.6624 | -1.7377E-01 | 2.5116E-02 | 3.241E-02 | -2.7327E-02 | -4.8056E-03 | 2.0893E-02 | 4.6953E-02 |
| 10 | -4.6973 | -8.6354E-02 | -1.4178E-02 | -1.3371E-02 | 1.6181E-02 | 3.7075E-03 | -5.4067E-03 | -1.6163E-03 |
| 11 | -3.7961 | -2.6069E-03 | -2.9627E-02 | 2.9526E-03 | 3.4855E-03 | 1.2304E-03 | 6.1866E-04 | -5.5789E-04 |
| 12 | -14.977 | -1.0809E-01 | 2.0407E-02 | 5.506E-04 | -6.448E-05 | -6.189E-05 | -2.2891E-05 | 5.5702E-06 |
| 13 | -6.2462 | -4.1262E-02 | 8.5811E-03 | -1.4085E-03 | 9.5524E-05 | -1.5868E-06 | -2.7477E-07 | 1.4913E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.663 | mm | 0.0147 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.685 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
