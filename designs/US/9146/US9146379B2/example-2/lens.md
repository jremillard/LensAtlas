# Miniature camera lens, 3 elements, 2.33 mm, f/2.5

- lens: US9146379B2/example-2
- source: US9146379B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.33
- f_number: 2.5
- half_field_deg: 44.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 2.33 mm at f/2.5, with a half field of 44.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.099 | 0.371 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | 3.392 | 0.271 | air | asphere |
| 3 | -17.237 | 0.254 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -8.425 | 0.289 | air | asphere |
| 5 | 2.075 | 0.875 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 1.706 | 0.1 | air | asphere |
| 7 | infinity | 0.15 | 1.5168 / 64.2 |  |
| 8 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.162E-01 | 1.033E+00 | -3.525E+00 | -2.047E+01 | 8.529E+01 | 2.024E+02 | -9.032E+02 |
| 2 | 0 | -8.692E-02 | -8.742E-01 | 5.701E+00 | -1.94E+01 | -1.355E+01 | 1.751E+02 | -2.751E+02 |
| 3 | 0 | -8.135E-01 | 3.079E+00 | -1.528E+01 | 4.265E+01 | -2.764E+01 | -3.542E+01 | -2.469E+00 |
| 4 | 0 | -9.811E-01 | 2.564E+00 | -6.637E+00 | 1.153E+01 | -2.754E-01 | 7.934E+00 | -2.627E+01 |
| 5 | 0 | -7.403E-01 | 2.555E-01 | -9.664E-02 | -5.662E-02 | 3.46E-01 | -1.915E-02 | -1.174E-01 |
| 6 | 0 | -2.617E-01 | 3.157E-02 | 2.848E-02 | -1.494E-02 | -5.825E-03 | 5.284E-03 | -1.014E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.33 | mm | 0.00932 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.88 | mm | 0.023 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 30.52 | mm | 0.244 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -103.19 | mm | 0.826 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
