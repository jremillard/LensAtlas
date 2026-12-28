# Wide-angle lens, 6 elements, 1.97 mm, f/2.43

- lens: US10649179B2/embodiment-3
- source: US10649179B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.97
- f_number: 2.43
- half_field_deg: 60.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.97 mm at f/2.43, with a half field of 60.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.726 | 0.295 | 1.545 / 56.1 | element 1, asphere |
| 2 | 3.046 | 0.361 | air | asphere |
| 3 | infinity | -0.088 | air |  |
| 4 | 1.124 | 0.302 | 1.614 / 26 | element 2, asphere |
| 5 | 1.129 | 0.201 | air | asphere |
| 6 | infinity | 0.023 | air | stop |
| 7 | 7.657 | 0.427 | 1.545 / 56.1 | element 3, asphere |
| 8 | -2.228 | -0.008 | air | asphere |
| 9 | infinity | 0.103 | air |  |
| 10 | 1.65 | 0.568 | 1.545 / 56 | element 4, asphere |
| 11 | -1.279 | 0.136 | air | asphere |
| 12 | -0.69 | 0.27 | 1.614 / 26 | element 5, asphere |
| 13 | -2.164 | 0.239 | air | asphere |
| 14 | 1.46 | 1.055 | 1.544 / 56 | element 6, asphere |
| 15 | 1.671 | 0.45 | air | asphere |
| 16 | infinity | 0.11 | 1.517 / 64.2 |  |
| 17 | infinity | 0.336 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -90 | 3.5786E-01 | -4.0367E-01 | 3.4974E-01 | -1.9091E-01 | 5.8562E-02 | -7.48E-03 | 0 |
| 2 | -90 | 1.2858E+00 | -2.6E+00 | 4.7854E+00 | -4.909E+00 | 2.4832E+00 | -4.4657E-01 | 0 |
| 4 | 0 | -1.2019E-01 | -1.0938E+00 | 3.6371E+00 | -8.7633E+00 | 9.3878E+00 | -3.4178E+00 | 0 |
| 5 | -2.5875 | 1.9885E-01 | -1.9634E+00 | 1.5224E+01 | -5.3234E+01 | 7.8496E+01 | 0 | 0 |
| 7 | -1.0227 | -2.2916E-01 | -1.2909E+00 | 7.0205E+00 | -2.4884E+01 | 2.2674E+01 | 0 | 0 |
| 8 | 0.87838 | -1.4798E+00 | 4.5768E+00 | -1.4535E+01 | 2.7036E+01 | -2.6646E+01 | 0 | 0 |
| 10 | -28.218 | -4.8061E-01 | 1.0739E+00 | -1.1511E+00 | 1.2282E+00 | -7.5361E-01 | -1.2008E+00 | 0 |
| 11 | -12.738 | -8.4587E-01 | 4.702E-01 | 5.4402E+00 | -2.0446E+01 | 2.9481E+01 | -1.6204E+01 | 0 |
| 12 | -2.0878 | 9.4784E-02 | 4.5012E-01 | 1.8353E+00 | -1.3588E+01 | 2.1554E+01 | -1.1022E+01 | 0 |
| 13 | -3.3094 | -5.5563E-02 | 2.157E+00 | -5.4097E+00 | 6.3799E+00 | -4.0511E+00 | 1.3505E+00 | -1.8605E-01 |
| 14 | -18.452 | -1.3996E-01 | 5.3708E-02 | 4.6715E-02 | -8.2739E-02 | 4.5319E-02 | -1.0774E-02 | 8.602E-04 |
| 15 | -7.4936 | -8.6749E-02 | 5.3038E-02 | -3.8087E-02 | 1.9653E-02 | -6.5157E-03 | 1.1875E-03 | -9.0911E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.97 | mm | 0.00788 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.59 | mm | 0.0207 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 17.28 | mm | 0.138 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.22 | mm | 0.0258 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.42 | mm | 0.0114 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.78 | mm | 0.0142 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 7.68 | mm | 0.0614 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
