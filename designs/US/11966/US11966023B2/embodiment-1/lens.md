# Miniature camera lens, 8 elements, 6.769 mm, f/2.48

- lens: US11966023B2/embodiment-1
- source: US11966023B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.769
- f_number: 2.48
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 8 elements and 16 aspheric surfaces. The focal length is 6.769 mm at f/2.48, with a half field
of 23.2 degrees.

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
- Half field: 23.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.71 | air | stop in the patent, stop |
| 2 | 1.616 | 0.994 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | -5.153 | 0.025 | air | 2 in the patent, asphere |
| 4 | -8.929 | 0.21 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | -6.645 | 0.083 | air | 4 in the patent, asphere |
| 6 | -12.728 | 0.2 | 1.6153 / 25.94 | 5 in the patent, element 3, asphere |
| 7 | 1.528 | 0.076 | air | 6 in the patent, asphere |
| 8 | 5.779 | 0.233 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 14.366 | 0.365 | air | 8 in the patent, asphere |
| 10 | -18.58 | 0.2 | 1.5439 / 55.95 | 9 in the patent, element 5, asphere |
| 11 | 9.783 | 0.028 | air | 10 in the patent, asphere |
| 12 | 39.497 | 0.242 | 1.67 / 19.39 | 11 in the patent, element 6, asphere |
| 13 | -22.341 | 1.738 | air | 12 in the patent, asphere |
| 14 | -5.172 | 0.394 | 1.67 / 19.39 | 13 in the patent, element 7, asphere |
| 15 | -4.246 | 0.106 | air | 14 in the patent, asphere |
| 16 | -2.291 | 0.551 | 1.5439 / 55.95 | 15 in the patent, element 8, asphere |
| 17 | -3.675 | 0.081 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.413 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.10958 | -2.3193E-03 | -2.7344E-03 | 7.4609E-03 | -1.7051E-02 | 2.0915E-02 | -1.543E-02 | 5.85E-03 |
| 3 | -88.526 | 6.675E-02 | -1.0578E-01 | 2.1529E-01 | -2.6911E-01 | 1.9607E-01 | -8.1838E-02 | 1.5972E-02 |
| 4 | -8.9771 | 8.8349E-02 | -1.5581E-01 | 3.2157E-01 | -3.7147E-01 | 2.7092E-01 | -1.3053E-01 | 4.5562E-02 |
| 5 | 0.24981 | 2.4709E-01 | -4.2164E-01 | 5.2113E-01 | -3.0319E-01 | 4.8576E-02 | -1.9266E-02 | 7.8701E-02 |
| 6 | -99 | 1.9354E-01 | -2.7016E-01 | -7.1016E-01 | 3.4855E+00 | -6.7094E+00 | 7.4766E+00 | -5.0118E+00 |
| 7 | -9.3932 | -3.3914E-02 | 5.0726E-01 | -2.3829E+00 | 4.7893E+00 | -5.853E+00 | 4.9852E+00 | -3.1272E+00 |
| 8 | -31.495 | -1.6805E-02 | 7.2122E-01 | -1.385E+00 | -4.3782E-01 | 6.8193E+00 | -1.4151E+01 | 1.4695E+01 |
| 9 | 99.058 | 1.9836E-01 | 1.5172E-01 | 1.0842E-01 | -2.4564E+00 | 1.0506E+01 | -2.2769E+01 | 2.7393E+01 |
| 10 | 98.967 | -3.6718E-02 | -2.9842E-01 | -2.1269E-01 | 1.7275E+00 | -5.4544E+00 | 1.2426E+01 | -1.7522E+01 |
| 11 | -98.996 | -7.4244E-02 | -4.496E-02 | -2.1699E-01 | -5.9716E-02 | 1.8217E+00 | -3.8465E+00 | 3.8562E+00 |
| 12 | 99 | -6.2834E-02 | 3.28E-01 | -3.6266E-01 | 3.3798E-01 | -5.2867E-01 | 6.7747E-01 | -4.7986E-01 |
| 13 | -96.576 | -2.3681E-02 | 1.5807E-01 | -1.5184E-01 | 4.9709E-01 | -1.1379E+00 | 1.274E+00 | -7.5196E-01 |
| 14 | 1.6246 | -3.9007E-02 | 3.7241E-02 | -7.2386E-02 | 6.8881E-02 | -3.7982E-02 | 1.3242E-02 | -2.8471E-03 |
| 15 | 1.4271 | -1.37E-02 | -1.8941E-02 | -3.5616E-03 | 2.1062E-02 | -1.6829E-02 | 6.7321E-03 | -1.476E-03 |
| 16 | -4.224 | 1.1953E-02 | -1.2231E-01 | 1.6358E-01 | -1.085E-01 | 4.22E-02 | -1.0069E-02 | 1.4516E-03 |
| 17 | -9.6428 | -1.8019E-02 | -5.2742E-02 | 7.4647E-02 | -4.8211E-02 | 1.8339E-02 | -4.3978E-03 | 6.5771E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -7.7322E-04 | -1.1957E-04 |
| 3 | -4.9625E-05 | -3.223E-04 |
| 4 | -1.1119E-02 | 1.1233E-03 |
| 5 | -4.5122E-02 | 3.5295E-03 |
| 6 | 1.8866E+00 | -3.077E-01 |
| 7 | 1.3168E+00 | -2.6781E-01 |
| 8 | -8.0672E+00 | 1.8534E+00 |
| 9 | -1.7519E+01 | 4.6404E+00 |
| 10 | 1.3519E+01 | -4.3718E+00 |
| 11 | -1.954E+00 | 3.8995E-01 |
| 12 | 1.6962E-01 | -2.3462E-02 |
| 13 | 2.2606E-01 | -2.7191E-02 |
| 14 | 3.4133E-04 | -1.7376E-05 |
| 15 | 1.6876E-04 | -7.8851E-06 |
| 16 | -1.1597E-04 | 3.9378E-06 |
| 17 | -5.6311E-05 | 2.1137E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.769 | mm | 0.0271 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.2 deg | 2.934 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
