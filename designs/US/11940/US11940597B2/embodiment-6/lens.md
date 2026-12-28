# Telephoto lens, 4 elements, 19.65 mm, f/3.57

- lens: US11940597B2/embodiment-6
- source: US11940597B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: telephoto lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.65
- f_number: 3.57
- half_field_deg: 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens system,
imaging apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 19.65 mm at f/3.57, with a half field of 9.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.948 | 2.357 | 1.544 / 56 | element 1, asphere |
| 2 | -13.279 | 0.05 | air | asphere |
| 3 | -19.41 | 1.346 | 1.639 / 23.5 | element 2, asphere |
| 4 | 14.576 | 0.22 | air | asphere |
| 5 | infinity | 6.096 | air | stop |
| 6 | 9.369 | 2.049 | 1.686 / 18.4 | element 3, asphere |
| 7 | 79.914 | 3.83 | air | asphere |
| 8 | -38.844 | 0.622 | 1.704 / 14 | element 4, asphere |
| 9 | 9.465 | 4 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.676 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.59507 | -8.8785E-06 | 3.3324E-06 | -1.7636E-06 | -5.8212E-08 | 6.7254E-08 | -8.4833E-09 | 3.3037E-10 |
| 2 | 0 | 2.6045E-04 | 5.8615E-05 | -3.5778E-05 | 7.425E-06 | -7.5316E-08 | -1.17E-07 | 8.5548E-09 |
| 3 | 0 | -1.673E-03 | 1.319E-04 | -1.0591E-05 | -3.9711E-07 | 1.0763E-06 | -2.0899E-07 | 1.18E-08 |
| 4 | -32.707 | -7.7081E-04 | -4.0313E-06 | 4.1554E-05 | -1.4088E-05 | 2.6805E-06 | -2.7661E-07 | 1.1878E-08 |
| 6 | 0 | -7.304E-04 | -8.0747E-06 | 1.0747E-06 | -5.6075E-07 | 9.9569E-08 | -8.7297E-09 | 2.8394E-10 |
| 7 | 0 | -1.1632E-03 | 4.4633E-06 | -4.2799E-07 | -4.1366E-07 | 1.0149E-07 | -1.0262E-08 | 3.652E-10 |
| 8 | 0 | -1.6055E-02 | 1.7845E-03 | -1.6293E-04 | 9.9086E-06 | 1.8061E-07 | -8.3706E-08 | 4.0992E-09 |
| 9 | 0 | -1.5543E-02 | 2.2583E-03 | -2.8613E-04 | 3.0567E-05 | -2.3232E-06 | 1.0464E-07 | -2.0767E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.65 | mm | 0.0786 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.21 | mm | 0.0817 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.84 | mm | 0.103 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.29 | mm | 0.122 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.75 | mm | 0.086 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
