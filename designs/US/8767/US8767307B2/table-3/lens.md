# Wide-angle lens, 5 elements, 1 mm, f/7.1

- lens: US8767307B2/table-3
- source: US8767307B2
- example: Table 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 7.1
- half_field_deg: 66.5
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Olympus Medical Systems Corp. from the patent "Objective optical system". It
has 5 elements and 3 aspheric surfaces. The focal length is 1 mm at f/7.1, with a half field of 66.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10.506 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0588 | air | stop |
| 2 | -0.8303 | 0.4203 | 1.73234 / 54.68 | element 1 |
| 3 | -0.3175 | 0.1051 | 1.93429 / 18.9 | element 2 |
| 4 | -0.5661 | 0.021 | air | asphere |
| 5 | -2.9598 | 0.5293 | 1.53336 / 56 | element 3 |
| 6 | -1.492 | 0.021 | air | asphere |
| 7 | -11.9054 | 0.4069 | 1.73234 / 54.68 | element 4 |
| 8 | -2.0416 | 0.021 | air |  |
| 9 | 1.6084 | 0.3502 | 1.53336 / 56 | element 5, asphere |
| 10 | 1.146 | 0.4678 | air |  |
| 11 | infinity | 0.4202 | 1.51825 / 64.14 |  |
| 12 | infinity | 0.07 | air |  |
| 13 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -0.503 | 7.1355E-01 | -9.1217E-01 | 0 |
| 6 | 0.2997 | -7.2345E-01 | 6.7007E-01 | -7.3451E-01 |
| 9 | 0.2571 | 4.72E-03 | 2.5175E-03 | -3.3216E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 66.5 deg | 0.922 | mm | 0.0184 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- An AI added the object distance and the image distance from the table by hand.
- A second AI compared the numbers with the text of the patent and found no mistake.
