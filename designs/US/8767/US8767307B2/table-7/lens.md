# Wide-angle lens, 5 elements, 1 mm, f/7.1

- lens: US8767307B2/table-7
- source: US8767307B2
- example: Table 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 7.1
- half_field_deg: 67.3
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Olympus Medical Systems Corp. from the patent "Objective optical system". It
has 5 elements and 3 aspheric surfaces. The focal length is 1 mm at f/7.1, with a half field of 67.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10.8206 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2885 | 1.51825 / 64.14 |  |
| 2 | infinity | 0 | air |  |
| 3 | infinity | 0.0606 | air | stop |
| 4 | -0.6889 | 0.4743 | 1.53336 / 56 | element 1 |
| 5 | -0.5236 | 0.0216 | air | asphere |
| 6 | -5.0892 | 0.5172 | 1.53336 / 56 | element 2 |
| 7 | -1.5171 | 0.0216 | air | asphere |
| 8 | 15.8237 | 0.6654 | 1.73234 / 54.68 | element 3 |
| 9 | -1.1797 | 0.1443 | 1.93429 / 18.9 | element 4 |
| 10 | -1.8042 | 0.0216 | air |  |
| 11 | 7.1895 | 0.3607 | 1.53336 / 56 | element 5, asphere |
| 12 | 2.4561 | 0.1918 | air |  |
| 13 | infinity | 0.4328 | 1.51825 / 64.14 |  |
| 14 | infinity | 0.0721 | air |  |
| 15 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -0.5602 | 8.2684E-01 | -8.8005E-01 | 0 |
| 7 | 0.3086 | -6.0835E-01 | 3.5648E-01 | -4.1914E-01 |
| 11 | -0.8426 | -3.214E-02 | -2.8034E-02 | 9.1159E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 67.3 deg | 0.949 | mm | 0.019 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- An AI added the object distance and the image distance from the table by hand.
- A second AI compared the numbers with the text of the patent and found no mistake.
