# Zoom lens, 5 elements, 9.52 to 14.52 mm, f/2.86 to 4.4

- lens: US12210143B2/embodiment-4
- source: US12210143B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 9.52 to 14.52
- f_number: 2.86 to 4.4
- half_field_deg: 15.1 to 9.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by LARGAN PRECISION CO., LTD. from the patent "Image system lens assembly, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 9.52 to 14.52 mm at f/2.86 to 4.4, with a half field of 15.1 to 9.9 degrees. The table gives 2
positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 9.52 | 2.86 | 15.1 | 5.651 | 2.404 | 0.551 |
| 2 | 14.52 | 4.4 | 9.9 | 2.315 | 0.635 | 5.656 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.245 | air |  |
| 2 | 7.555 | 1.729 | 1.545 / 56.1 | element 1, asphere |
| 3 | 6.8183 | 0.526 | air | asphere |
| 4 | 15.6872 | 0.6 | 1.614 / 25.6 | element 2, asphere |
| 5 | 16.6233 | d5 | air | asphere |
| 6 | infinity | -0.359 | air | stop |
| 7 | 3.3809 | 1.339 | 1.544 / 56 | element 3, asphere |
| 8 | 200.4008 | d8 | air | asphere |
| 9 | -4.4079 | 1.5 | 1.705 / 14 | element 4, asphere |
| 10 | -5.8972 | 0.918 | air | asphere |
| 11 | infinity | 1.5 | 1.544 / 56 | element 5, asphere |
| 12 | 5.403 | d12 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.47039 | -1.70916E-03 | -3.01991E-04 | 4.16107E-05 | -5.85951E-06 | 6.75657E-07 | -4.56855E-08 | 1.23129E-09 |
| 3 | -7.04709 | -2.49685E-03 | -2.38218E-03 | 6.72303E-04 | -1.09749E-04 | 1.04102E-05 | -5.47784E-07 | 1.4179E-08 |
| 4 | -5.50468 | 5.80242E-03 | -3.52501E-03 | 1.28626E-03 | -2.83551E-04 | 3.35745E-05 | -2.34099E-06 | 9.6736E-08 |
| 5 | 4.42014 | 6.39873E-03 | -2.10834E-03 | 9.86225E-04 | -2.65194E-04 | 3.31617E-05 | -2.01827E-06 | 5.03902E-08 |
| 7 | 0.48638 | 1.69816E-03 | 1.34105E-04 | 3.71819E-04 | -1.41589E-04 | 3.74711E-05 | -2.7018E-06 | 0 |
| 8 | 0 | 9.00309E-03 | 2.82213E-04 | 1.36311E-03 | -8.05943E-04 | 2.81941E-04 | -3.11754E-05 | 0 |
| 9 | 0 | 1.3082E-02 | -5.20374E-04 | 6.26379E-04 | -5.99953E-04 | 2.23634E-04 | -2.66222E-05 | 0 |
| 10 | 0 | 7.50102E-03 | 1.29378E-03 | -3.26277E-04 | 5.13069E-05 | -2.65206E-05 | 8.16579E-06 | 0 |
| 11 | 0 | -1.73148E-02 | 3.44253E-03 | -6.10845E-04 | -5.35728E-05 | 4.26081E-05 | -8.25974E-06 | 1.0435E-06 |
| 12 | -11.4345 | -9.08696E-03 | 1.64979E-03 | -6.21169E-05 | -1.73188E-04 | 6.7161E-05 | -1.03954E-05 | 6.17749E-07 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | -1.20891E-10 |
| 4 | -1.76914E-09 |
| 5 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.52 | mm | 0.0381 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -745.27 | mm | 5.96 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 364.63 | mm | 2.92 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.31 | mm | 0.0505 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -42.43 | mm | 0.339 | printed | TABLE-US-00010 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.93 | mm | 0.0794 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 14.52 | mm | 0.0581 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- Zoom lens; the states with the object at infinity are given.
