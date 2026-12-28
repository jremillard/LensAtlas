# Miniature camera lens, 6 elements, 3.367 mm, f/2.74

- lens: US12222470B2/embodiment-1
- source: US12222470B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.367
- f_number: 2.74
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.367 mm at f/2.74, with a half field
of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.098 | air | stop in the patent, stop |
| 2 | 1.563 | 0.434 | 1.5352 / 56.09 | 1 in the patent, element 1, asphere |
| 3 | 8.247 | 0.363 | air | 2 in the patent, asphere |
| 4 | 10.641 | 0.3 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 2.943 | 0.147 | air | 4 in the patent, asphere |
| 6 | 5.33 | 0.42 | 1.5352 / 56.09 | 5 in the patent, element 3, asphere |
| 7 | 159.879 | 0.135 | air | 6 in the patent, asphere |
| 8 | -1.668 | 0.3 | 1.6713 / 19.24 | 7 in the patent, element 4, asphere |
| 9 | -2.099 | 0.078 | air | 8 in the patent, asphere |
| 10 | 2.055 | 0.44 | 1.5441 / 49.05 | 9 in the patent, element 5, asphere |
| 11 | -334.143 | 0.238 | air | 10 in the patent, asphere |
| 12 | 1.361 | 0.377 | 1.5658 / 37.14 | 11 in the patent, element 6, asphere |
| 13 | 0.75 | 0.257 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5163 / 64.14 | 13 in the patent |
| 15 | infinity | 0.61 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.9948E-02 | -1.0474E-01 | 1.4426E+00 | -1.6835E+01 | 1.1068E+02 | -4.4106E+02 | 1.0421E+03 |
| 3 | 0 | -8.7235E-02 | 1.2488E-02 | -1.167E+00 | 8.0952E+00 | -3.9036E+01 | 1.197E+02 | -2.2592E+02 |
| 4 | 0 | -1.8591E-01 | 1.9301E-01 | -1.7021E+00 | 6.8204E+00 | -1.6366E+01 | 2.192E+01 | -1.3081E+01 |
| 5 | 0 | -1.7987E-01 | 3.4499E-01 | -6.9351E-01 | -3.4387E-01 | 6.246E+00 | -1.6295E+01 | 2.1391E+01 |
| 6 | 0 | -1.9464E-01 | -2.398E-01 | 3.2711E+00 | -1.3962E+01 | 3.3298E+01 | -4.7715E+01 | 4.032E+01 |
| 7 | 0 | -2.647E-01 | 2.5014E-02 | 1.3705E+00 | -5.0848E+00 | 1.0522E+01 | -1.3917E+01 | 1.1575E+01 |
| 8 | 0.036311 | -2.6188E-01 | 2.2324E+00 | -7.4808E+00 | 1.6939E+01 | -2.5431E+01 | 2.4686E+01 | -1.4792E+01 |
| 9 | 0.15583 | -3.7337E-01 | 1.7222E+00 | -4.5159E+00 | 7.9974E+00 | -9.2264E+00 | 6.8331E+00 | -3.1181E+00 |
| 10 | -4.4305 | 1.4922E-01 | -4.349E-01 | 4.6992E-01 | -2.3449E-01 | -1.4192E-02 | 6.9992E-02 | -3.1009E-02 |
| 11 | 30 | 4.86E-01 | -1.1543E+00 | 1.5119E+00 | -1.2402E+00 | 6.5024E-01 | -2.1858E-01 | 4.5682E-02 |
| 12 | -11.3 | -3.0155E-01 | -3.7251E-02 | 2.4232E-01 | -1.6645E-01 | 5.4991E-02 | -9.7312E-03 | 8.5251E-04 |
| 13 | -4.5569 | -2.6586E-01 | 1.9957E-01 | -9.9586E-02 | 3.1277E-02 | -5.0887E-03 | 1.891E-05 | 1.4095E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.3439E+03 | 7.2788E+02 |
| 3 | 2.3787E+02 | -1.0649E+02 |
| 4 | 8.3829E-01 | 1.4144E+00 |
| 5 | -1.3763E+01 | 3.535E+00 |
| 6 | -1.8321E+01 | 3.403E+00 |
| 7 | -5.4634E+00 | 1.1049E+00 |
| 8 | 4.949E+00 | -7.0532E-01 |
| 9 | 7.9465E-01 | -8.6397E-02 |
| 10 | 5.8214E-03 | -4.1272E-04 |
| 11 | -5.3992E-03 | 2.7482E-04 |
| 12 | -2.3362E-05 | -8.2677E-07 |
| 13 | -2.1706E-05 | 1.0713E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.367 | mm | 0.0135 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.524 | mm | 0.0282 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.157 | mm | 0.0493 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.292 | mm | 0.0823 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -16.807 | mm | 0.134 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.756 | mm | 0.03 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.795 | mm | 0.0304 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.5 deg | 2.671 | mm | 0.0534 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
