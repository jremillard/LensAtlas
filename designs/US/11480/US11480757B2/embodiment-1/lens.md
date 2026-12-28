# Telephoto lens, 3 elements, 28.23 mm, f/3.53

- lens: US11480757B2/embodiment-1
- source: US11480757B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.23
- f_number: 3.53
- half_field_deg: 5.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, imaging
apparatus and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length is
28.23 mm at f/3.53, with a half field of 5.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.541 | 1.709 | 1.584 / 28.2 | element 1, asphere |
| 2 | 15.975 | 0.06 | air | asphere |
| 3 | 8.887 | 0.553 | 1.65 / 21.5 | element 2, asphere |
| 4 | 3.741 | 1.326 | air | asphere |
| 5 | 14.695 | 0.9 | 1.81 / 40.9 | element 3, asphere |
| 6 | 193.424 | 0.03 | air | asphere |
| 7 | infinity | 5 | air | stop |
| 8 | infinity | 13.007 | 1.772 / 49.6 |  |
| 9 | infinity | 1 | air |  |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 9.835 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0627 | -1.3161E-04 | 1.5293E-07 | -4.8187E-06 | 4.6481E-07 | -3.0004E-08 | 1.5948E-09 | -4.1036E-11 |
| 2 | -20.057 | -4.5068E-03 | 1.436E-03 | -2.5597E-04 | 2.549E-05 | -1.4345E-06 | 4.2849E-08 | -5.3363E-10 |
| 3 | 0.07856 | -4.1303E-03 | 1.0869E-03 | -1.9981E-04 | 2.0669E-05 | -1.1879E-06 | 3.4707E-08 | -3.8851E-10 |
| 4 | -0.040977 | -2.4875E-04 | -2.8403E-04 | -1.0592E-04 | 2.9615E-05 | -3.5437E-06 | 2.0393E-07 | -4.8103E-09 |
| 5 | -1.278 | 1.7967E-03 | -1.1273E-04 | -9.5972E-05 | 2.1512E-05 | -2.1464E-06 | 1.0941E-07 | -2.2889E-09 |
| 6 | -99 | 1.0398E-03 | -1.5121E-04 | -4.5258E-05 | 1.1965E-05 | -1.2727E-06 | 6.8595E-08 | -1.5191E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.23 | mm | 0.113 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.69 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.37 | mm | 0.083 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.59 | mm | 0.157 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
