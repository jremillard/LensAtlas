# Infrared lens, 4 elements, 3.355 mm, f/0.832

- lens: US11320630B2/example-3
- source: US11320630B2
- example: Numerical Example 3, TABLE-US-00007 in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.355
- f_number: 0.832
- half_field_deg: 89.51
- wavelength_um: 10
- reading: program

## Description

An infrared lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Lens
system, interchangeable lens device, and camera system". It has 4 elements and 3 aspheric surfaces.
The focal length is 3.355 mm at f/0.83, with a half field of 89.51 degrees.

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
- Half field: 89.5074 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.591 | 1 | 2.585 | element 1 |
| 2 | 6.12 | 6.57 | air | asphere |
| 3 | -12.326 | 3 | 2.585 | element 2 |
| 4 | -11.5 | 4.4 | air |  |
| 5 | infinity | 1.7 | air | stop |
| 6 | 9.952 | 1.8 | 2.585 | element 3, asphere |
| 7 | 15.611 | 3.89 | air |  |
| 8 | 10.699 | 1.91 | 2.585 | element 4 |
| 9 | 38.812 | 3.47 | air | asphere |
| 10 | infinity | 1 | 4.0031 |  |
| 11 | infinity | 0.85 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 4.87138E-04 | -4.8E-05 | 3E-06 | -7.84573E-08 | 0 |
| 6 | 0 | -6.1E-05 | 3E-06 | -1.85874E-07 | 5.28598E-09 | -5.15391E-11 |
| 9 | 0 | 4.68593E-04 | -3.8E-05 | 4E-06 | -1.47073E-07 | 2.33941E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.35524 | mm | 0.0134 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Image height 4.08 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, Abbe numbers.
- The column Y of the lens table is the effective radius; no Abbe numbers are printed.
- The focus on the axis is not sharp with the printed numbers and F-number. The aspheric terms are
  printed with few digits, and rounding alone can cause this.
