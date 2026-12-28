# Miniature camera lens, 6 elements, 3.91 mm, f/2.2

- lens: US9239447B1/embodiment-6
- source: US9239447B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.91
- f_number: 2.2
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.91 mm at f/2.2, with a half field of 44 degrees.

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
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.105 | air | stop |
| 2 | 2.673 | 0.6 | 1.544 / 55.9 | element 1, asphere |
| 3 | 13.824 | 0.341 | air | asphere |
| 4 | 86.607 | 0.63 | 1.544 / 55.9 | element 2, asphere |
| 5 | -3.8 | 0.386 | air | asphere |
| 6 | -1.259 | 0.243 | 1.639 / 23.5 | element 3, asphere |
| 7 | -2.366 | 0.05 | air | asphere |
| 8 | -2.618 | 0.25 | 1.639 / 23.5 | element 4, asphere |
| 9 | -5.735 | 0.05 | air | asphere |
| 10 | 2.633 | 1.05 | 1.544 / 55.9 | element 5, asphere |
| 11 | -122.572 | 0.05 | air | asphere |
| 12 | 1.607 | 0.965 | 1.583 / 30.2 | element 6, asphere |
| 13 | 1.474 | 0.9 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.186 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.60263 | -2.3606E-02 | -3.8197E-03 | -4.6795E-02 | 7.6293E-02 | -6.6167E-02 | -4.9707E-03 | 1.9535E-02 |
| 3 | 84.55 | -5.3745E-02 | -3.9427E-02 | 5.0638E-03 | -2.0026E-02 | 2.9834E-03 | 7.2619E-03 | -2.7633E-03 |
| 4 | 99 | -6.1838E-02 | -3.3129E-02 | -1.6296E-02 | -2.2223E-02 | 1.6078E-02 | 1.7733E-03 | -1.9365E-03 |
| 5 | 2.4541 | -6.2438E-02 | -3.8979E-02 | 1.3145E-02 | -1.2663E-02 | 1.2083E-02 | -4.7237E-03 | 3.6483E-04 |
| 6 | -1.0559 | -1.72E-01 | 3.2713E-01 | -6.2668E-01 | 8.8501E-01 | -7.1297E-01 | 2.9198E-01 | -4.6815E-02 |
| 7 | -1.7389 | 1.6149E-02 | -6.4404E-02 | 1.0018E-01 | -6.7568E-02 | 2.0598E-02 | -3.3138E-03 | 4.6998E-04 |
| 8 | -27.912 | -2.8042E-03 | 1.053E-02 | -8.0679E-03 | 1.554E-03 | -6.9879E-05 | -3.3567E-05 | -1.0978E-05 |
| 9 | -8.4729 | -6.2724E-02 | 4.916E-02 | -2.6157E-02 | 1.3673E-02 | -3.9984E-03 | 4.4361E-04 | -4.7093E-06 |
| 10 | -1.1832 | -1.3055E-02 | -1.2125E-02 | 6.7477E-03 | -1.9855E-03 | 3.0291E-04 | -2.0248E-05 | 1.6358E-07 |
| 11 | -99 | 9.2739E-02 | -5.5598E-02 | 1.7749E-02 | -3.5709E-03 | 4.4294E-04 | -3.0431E-05 | 8.6741E-07 |
| 12 | -1.5273 | -7.5045E-02 | -4.719E-04 | 2.2701E-03 | -1.1693E-04 | -3.0858E-05 | 3.8407E-06 | -1.2704E-07 |
| 13 | -1.8254 | -6.5561E-02 | 1.2037E-02 | -1.4549E-03 | 1.0343E-04 | -3.198E-06 | -1.687E-09 | 1.1475E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.91 | mm | 0.0156 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.98 | mm | 0.0478 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.71 | mm | 0.0537 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.61 | mm | 0.0369 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.78 | mm | 0.0622 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.75 | mm | 0.038 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 18.24 | mm | 0.146 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
