# Miniature camera lens, 7 elements, 7.06 mm, f/2.1

- lens: US9146380B2/example-2
- source: US9146380B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.06
- f_number: 2.1
- half_field_deg: 40.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 7.06 mm at f/2.1, with a half field of 40.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.376 | 1.222 | 1.5346 / 56.1 | element 1, asphere |
| 2 | -42.517 | -0.05 | air | asphere |
| 3 | infinity | 0.113 | air | stop |
| 4 | 22.6 | 0.3 | 1.6355 / 24 | element 2, asphere |
| 5 | 5.867 | 0.03 | air | asphere |
| 6 | 9.704 | 0.55 | 1.5346 / 56.1 | element 3, asphere |
| 7 | -49.191 | 0.902 | air | asphere |
| 8 | -3.593 | 0.513 | 1.6355 / 24 | element 4, asphere |
| 9 | -3.349 | 0.009 | air | asphere |
| 10 | -140.096 | 0.797 | 1.6355 / 24 | element 5, asphere |
| 11 | 12.288 | 0.37 | air | asphere |
| 12 | 6.574 | 1.204 | 1.5346 / 56.1 | element 6, asphere |
| 13 | 5.977 | 0.384 | air | asphere |
| 14 | 9.315 | 1.525 | 1.5346 / 56.1 | element 7, asphere |
| 15 | 4.593 | 0.44 | air | asphere |
| 16 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.345 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.965E-03 | -3.163E-04 | -2.704E-04 | -8.336E-06 | -1.271E-06 | 1.969E-07 | 5.583E-08 |
| 2 | 0 | 1.203E-02 | -1.415E-02 | 5.161E-03 | -9.595E-04 | 8.081E-05 | -1.836E-06 | -4.84E-07 |
| 4 | 0 | 1.365E-02 | -1.977E-02 | 7.89E-03 | -1.308E-03 | 6.801E-05 | -2.846E-06 | -1.083E-07 |
| 5 | 0 | 7.248E-03 | -1.265E-02 | 3.664E-03 | -2.756E-04 | -3.387E-05 | -1.169E-05 | 9.552E-07 |
| 6 | 0 | 1.236E-02 | -2.626E-03 | 1.167E-03 | -4.452E-05 | -1.29E-05 | -1.228E-06 | -1.707E-06 |
| 7 | 0 | -1.956E-03 | 2.108E-03 | 7.792E-04 | -5.058E-04 | 6.916E-05 | 7.074E-06 | -4.781E-06 |
| 8 | 0 | -1.579E-02 | 1.663E-03 | 7.286E-05 | -1.883E-04 | -1.452E-06 | 2.09E-06 | 5.824E-07 |
| 9 | 0 | -7.842E-03 | 1.896E-03 | 1.18E-04 | 1.366E-05 | -2.64E-05 | 2.516E-07 | 2.843E-06 |
| 10 | 0 | -6.684E-03 | -1.414E-03 | -7.3E-05 | -1.783E-06 | -1.157E-06 | 4.678E-07 | -3.611E-07 |
| 11 | 0 | -9.334E-03 | -7.328E-04 | 1.127E-04 | 1.688E-06 | 1.388E-07 | -4.84E-08 | -1.301E-09 |
| 12 | 0 | -1.284E-02 | -3.041E-04 | -3.322E-06 | 1.745E-06 | 4.153E-07 | 2.627E-08 | -4.103E-09 |
| 13 | 0 | -1.036E-02 | -4.358E-05 | 2.821E-07 | -4.786E-07 | 3.614E-08 | 1.008E-09 | -1.64E-10 |
| 14 | 0 | -1.983E-02 | 1.289E-03 | -2.257E-05 | -2.681E-07 | -5.283E-10 | 3.76E-11 | 1.055E-11 |
| 15 | -4.229 | -8.594E-03 | 4.39E-04 | -1.275E-05 | 1.463E-07 | 1.051E-08 | -5.125E-10 | 6.372E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.06 | mm | 0.0282 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
