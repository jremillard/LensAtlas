# Wide-angle lens, 2 elements, 0.385 mm, f/2.76

- lens: US12019232B2/table-1
- source: US12019232B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.385
- f_number: 2.76
- half_field_deg: 62.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by JIANGXI LIANCHUANG ELECTRONIC CO., LTD. from the patent "Endoscope lens, camera
module and endoscope". It has 2 elements and 4 aspheric surfaces. The focal length is 0.385 mm at
f/2.76, with a half field of 62.5 degrees.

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
- Half field: 62.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.039083 | air | stop in the patent, stop |
| 2 | -5.518499 | 0.396347 | 1.851 / 40.1 | 1 in the patent, element 1, asphere |
| 3 | -0.360885 | 0.017873 | air | 2 in the patent, asphere |
| 4 | -0.458848 | 0.430578 | 1.851 / 40.1 | 3 in the patent, element 2, asphere |
| 5 | -0.352798 | 0.05 | air | 4 in the patent, asphere |
| 6 | infinity | 0.21 | 1.517 / 64.21 | 5 in the patent |
| 7 | infinity | 0.153863 | air | 6 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 49.999098 | -4.847456E+00 | -5.07172E+02 | 1.289472E+04 | 1.843671E+05 | -1.876634E+07 |
| 3 | -6.805635 | -3.738569E+00 | -3.711547E+01 | 4.236333E+02 | -4.888397E+03 | 3.204418E+04 |
| 4 | -12.25898 | 2.78859E-02 | -4.45713E+01 | 2.147507E+02 | 1.74733E+03 | -6.953613E+03 |
| 5 | -2.872556 | -1.765773E+00 | -4.579382E+00 | 1.409523E+02 | -9.42151E+02 | 2.257683E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.385 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
