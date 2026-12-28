# Wide-angle lens, 5 elements, 1 mm, f/7.1

- lens: US8767307B2/table-9
- source: US8767307B2
- example: Table 9, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 7.1
- half_field_deg: 65
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Olympus Medical Systems Corp. from the patent "Objective optical system". It
has 5 elements and 3 aspheric surfaces. The focal length is 1 mm at f/7.1, with a half field of 65
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 8.9635 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.239 | 1.51825 / 64.14 |  |
| 2 | infinity | 0 | air |  |
| 3 | infinity | 0.0478 | air | stop |
| 4 | -0.6162 | 0.3537 | 1.53336 / 56 | element 1 |
| 5 | -0.3468 | 0.0179 | air | asphere |
| 6 | -1.8782 | 0.3257 | 1.53336 / 56 | element 2 |
| 7 | 21.765 | 0.0179 | air | asphere |
| 8 | 1.7277 | 0.1195 | 1.93429 / 18.9 | element 3 |
| 9 | 1.056 | 0.7833 | 1.73234 / 54.68 | element 4 |
| 10 | -2.5053 | 0.0179 | air |  |
| 11 | -5.0382 | 0.1972 | 1.53336 / 56 | element 5, asphere |
| 12 | 2.0594 | 0.1733 | air |  |
| 13 | infinity | 0.3585 | 1.51825 / 64.14 |  |
| 14 | infinity | 0.0598 | air |  |
| 15 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1.4851 | -5.9706E-01 | 3.8918E+00 | 0 |
| 7 | -114.7633 | -1.0752E+00 | 1.0417E+00 | -2.3817E+00 |
| 11 | -4.6981 | 1.0055E+00 | -1.1993E+00 | 2.7826E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 65.0 deg | 0.786 | mm | 0.0157 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- An AI added the object distance and the image distance from the table by hand.
- A second AI compared the numbers with the text of the patent and corrected: half field.
