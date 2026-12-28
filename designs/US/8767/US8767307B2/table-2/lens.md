# Wide-angle lens, 4 elements, 1 mm, f/7.12

- lens: US8767307B2/table-2
- source: US8767307B2
- example: Table 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 7.12
- half_field_deg: 66.2
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Olympus Medical Systems Corp. from the patent "Objective optical system". It
has 4 elements and 3 aspheric surfaces. The focal length is 1 mm at f/7.12, with a half field of
66.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10.5305 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.059 | air | stop |
| 2 | -0.7943 | 0.1053 | 1.93429 / 18.9 | element 1 |
| 3 | 0.8644 | 0.3121 | 1.73234 / 54.68 | element 2 |
| 4 | -0.5534 | 0.0211 | air | asphere |
| 5 | -3.7589 | 0.4001 | 1.73234 / 54.68 | element 3 |
| 6 | -1.0547 | 0.0246 | air | asphere |
| 7 | 2.1599 | 0.2106 | 1.53336 / 56 | element 4, asphere |
| 8 | 2.0675 | 0.8497 | air |  |
| 9 | infinity | 0.4212 | 1.51825 / 64.14 |  |
| 10 | infinity | 0.0702 | air |  |
| 11 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -0.4885 | 5.7879E-01 | -3.2845E-01 | 0 |
| 6 | 0.2599 | -4.6661E-01 | 9.5445E-02 | -4.5977E-01 |
| 7 | -0.1186 | 5.8487E-02 | -8.0494E-02 | 1.4847E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 66.2 deg | 0.924 | mm | 0.0185 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- An AI added the object distance and the image distance from the table by hand.
- A second AI compared the numbers with the text of the patent and found no mistake.
