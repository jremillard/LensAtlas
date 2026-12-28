# Wide-angle lens, 2 elements, 0.431 mm, f/2.82

- lens: US12019232B2/table-7
- source: US12019232B2
- example: Table 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.431
- f_number: 2.82
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by JIANGXI LIANCHUANG ELECTRONIC CO., LTD. from the patent "Endoscope lens, camera
module and endoscope". It has 2 elements and 4 aspheric surfaces. The focal length is 0.431 mm at
f/2.82, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.036238 | air | stop in the patent, stop |
| 2 | -1.390305 | 0.299434 | 1.851 / 40.1 | 1 in the patent, element 1, asphere |
| 3 | -0.337879 | 0.014941 | air | 2 in the patent, asphere |
| 4 | 3.69432 | 0.287934 | 1.693 / 53.2 | 3 in the patent, element 2, asphere |
| 5 | 10.089118 | 0.0414 | air | 4 in the patent, asphere |
| 6 | infinity | 0.21 | 1.517 / 64.21 | 5 in the patent |
| 7 | infinity | 0.116526 | air | 6 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -30.502214 | -7.947864E+00 | -6.07916E+02 | 2.362574E+04 | 2.007734E+06 | -3.456522E+07 |
| 3 | -5.238409 | -1.488791E+01 | 5.136952E+01 | 2.634288E+03 | -8.192043E+04 | 7.104203E+05 |
| 4 | 49.997994 | 1.455697E+00 | -4.348394E+00 | -4.864979E+01 | 9.608992E+01 | 4.749488E+03 |
| 5 | -40.511618 | 4.789144E+00 | -2.593538E+01 | -2.827323E+01 | 2.818327E+02 | 1.520219E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.431 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants.
