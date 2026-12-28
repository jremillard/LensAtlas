# Infrared lens, 3 elements, 3.365 mm, f/0.9618

- lens: US11320630B2/example-1
- source: US11320630B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: infrared lens
- elements: 3
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.365
- f_number: 0.9618
- half_field_deg: 92
- wavelength_um: 10
- reading: program

## Description

An infrared lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Lens
system, interchangeable lens device, and camera system". It has 3 elements and 5 aspheric surfaces.
The focal length is 3.365 mm at f/0.96, with a half field of 92 degrees.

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
- Half field: 92 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.05 | 3 | 2.585 | element 1 |
| 2 | 7.19 | 5.27 | air | asphere |
| 3 | -16.06 | 3.4 | 2.585 | element 2, asphere |
| 4 | -14.04 | 2.88 | air | asphere |
| 5 | infinity | 0.39 | air | stop |
| 6 | 31.4 | 6.08 | 2.585 | element 3, asphere |
| 7 | -12.6 | 5.5 | air | asphere |
| 8 | infinity | 1 | 4.0031 |  |
| 9 | infinity | 0.93 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.87634E-04 | -1.7E-05 | 1E-06 | -2.35619E-08 | -5.28028E-28 |
| 3 | 4.95893 | -7.12178E-04 | -1E-05 | -2.223E-07 | 2.66781E-08 | 0 |
| 4 | 0 | -2.63056E-04 | 1.4E-05 | -1E-06 | 4.79774E-08 | 0 |
| 6 | 0 | -2.92952E-04 | 1E-06 | 0 | 0 | 0 |
| 7 | 0 | 9.4E-05 | -3E-06 | 6.96572E-08 | -7.50489E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.365 | mm | 0.0135 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 4.07352 mm: a field angle of 90 degrees or more can not be set up as an angle.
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
