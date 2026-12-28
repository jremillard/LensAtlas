# Wide-angle lens, 5 elements, 1 mm, f/7.1

- lens: US8767307B2/table-4
- source: US8767307B2
- example: Table 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 7.1
- half_field_deg: 65.9
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Olympus Medical Systems Corp. from the patent "Objective optical system". It
has 5 elements and 3 aspheric surfaces. The focal length is 1 mm at f/7.1, with a half field of 65.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10.3535 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2071 | 1.51825 / 64.14 |  |
| 2 | infinity | 0 | air |  |
| 3 | infinity | 0.058 | air | stop |
| 4 | -0.7128 | 0.1035 | 1.93429 / 18.9 | element 1 |
| 5 | 0.9212 | 0.4097 | 1.73234 / 54.68 | element 2 |
| 6 | -0.5335 | 0.0207 | air | asphere |
| 7 | -11.873 | 0.4086 | 1.53336 / 56 | element 3 |
| 8 | -1.76 | 0.0242 | air | asphere |
| 9 | -13.2586 | 0.3382 | 1.73234 / 54.68 | element 4 |
| 10 | -2.2819 | 0.0207 | air |  |
| 11 | 3.6636 | 0.2761 | 1.53336 / 56 | element 5, asphere |
| 12 | 2.0883 | 0.6897 | air |  |
| 13 | infinity | 0.4141 | 1.51825 / 64.14 |  |
| 14 | infinity | 0.069 | air |  |
| 15 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -0.4108 | 4.7734E-01 | -1.2498E+00 | 0 |
| 8 | 0.2745 | -5.539E-01 | 3.3596E-01 | -3.9294E-01 |
| 11 | 0.0838 | 1.1642E-01 | -1.6562E-01 | 1.1267E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 65.9 deg | 0.908 | mm | 0.0182 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- An AI added the object distance and the image distance from the table by hand.
- A second AI compared the numbers with the text of the patent and found no mistake.
