# Infrared lens, 3 elements, 3.948 mm, f/1.0185

- lens: US11320630B2/example-4
- source: US11320630B2
- example: Numerical Example 4, TABLE-US-00010 in text.md
- type: infrared lens
- elements: 3
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.948
- f_number: 1.0185
- half_field_deg: 66
- wavelength_um: 10
- reading: program

## Description

An infrared lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Lens
system, interchangeable lens device, and camera system". It has 3 elements and 4 aspheric surfaces.
The focal length is 3.948 mm at f/1.02, with a half field of 66 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 10 um (assumed, the table does not give one).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.05 | 3 | 2.585 | element 1 |
| 2 | 8.741 | 6.306 | air | asphere |
| 3 | -19.673 | 3.4 | 2.585 | element 2 |
| 4 | -18.101 | 5.572 | air | asphere |
| 5 | infinity | 0.392 | air | stop |
| 6 | 15.832 | 6.08 | 2.585 | element 3, asphere |
| 7 | -25.806 | 5.5 | air | asphere |
| 8 | infinity | 1 | 4.0031 |  |
| 9 | infinity | 0.85 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 1.29912E-04 | -4E-06 | 1.64946E-07 | -2.56654E-09 | -6.45713E-24 |
| 4 | 0 | 1.4586E-04 | 1.6E-05 | -1E-06 | 2.42182E-08 | 0 |
| 6 | 0 | 4.5E-05 | 4E-06 | 0 | 0 | 0 |
| 7 | 0 | 2.84459E-04 | 6E-06 | -1.57157E-07 | 8.96003E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.94832 | mm | 0.0158 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 66 deg | 4.07992 | mm | 0.0816 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, Abbe
  numbers.
- The column Y of the lens table is the effective radius; no Abbe numbers are printed.
- The focus on the axis is not sharp with the printed numbers and F-number. The aspheric terms are
  printed with few digits, and rounding alone can cause this.
