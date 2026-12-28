# Wide-angle lens, 5 elements, 9 mm, f/2.8

- lens: US10976522B2/table-31
- source: US10976522B2
- example: Table 31, TABLE-US-00031 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- f_number: 2.8
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by HOYA CORPORATION from the patent "Imaging optical system". It has 5 elements
and 8 aspheric surfaces. The focal length is 9 mm at f/2.8, with a half field of 47.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.767 | 4.785 | 1.55332 / 71.7 | element 1, asphere |
| 2 | 5.076 | 3.536 | air | asphere |
| 3 | -33.854 | 3.374 | 1.68893 / 31.2 | element 2, asphere |
| 4 | 50.331 | 4.289 | air | asphere |
| 5 | infinity | 0.547 | air | stop |
| 6 | 5.32 | 1.738 | 1.55332 / 71.7 | element 3, asphere |
| 7 | -6.108 | 0.732 | air | asphere |
| 8 | 85.462 | 0.7 | 1.80809 / 22.8 | element 4 |
| 9 | 6.679 | 0.315 | air |  |
| 10 | 8.614 | 2.467 | 1.55332 / 71.7 | element 5, asphere |
| 11 | -8.288 | 2.072 | air | asphere |
| 12 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | -8.23041E-05 | 7.00905E-07 | 5.65264E-06 | -1.02244E-06 | 4.54297E-08 | -1.09151E-09 | 9.71866E-12 |
| 2 | -1 | -5.08344E-04 | -3.41674E-04 | 7.93703E-05 | -6.9004E-06 | 9.07237E-07 | -5.26223E-08 | 9.69389E-10 |
| 3 | -1 | 0 | 2.86031E-03 | -9.24875E-05 | -1.68689E-06 | 8.75093E-08 | 0 | 0 |
| 4 | -1 | 0 | 2.35317E-03 | -4.55561E-04 | 2.98937E-05 | 8.11515E-07 | 0 | 0 |
| 6 | 0 | 0 | -3.24229E-03 | -3.07854E-04 | -9.15142E-05 | 0 | 0 | 0 |
| 7 | 0 | 0 | 2.37758E-03 | -2.20321E-04 | -1.43761E-04 | 0 | 0 | 0 |
| 10 | 0 | 0 | -3.60292E-04 | 1.34459E-03 | -4.39174E-04 | 6.25012E-05 | -3.84598E-06 | 0 |
| 11 | 0 | 0 | -2.05502E-02 | 5.05222E-03 | -7.41569E-04 | 6.35498E-05 | -2.51475E-06 | 0 |

| surface | A16 | A18 |
|---|---|---|
| 1 | 2.82733E-14 | -6.07124E-16 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.051 | printed | TABLE-US-00031 or the text next to it |
| ih | image height of the chief ray, magnitude | 47.5 deg | 2.784 | mm | 0.0557 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
- **Doubtful value** `ih` (calculated 2.66824): the printed height may be that of the image sensor,
  or a rounded field angle.
