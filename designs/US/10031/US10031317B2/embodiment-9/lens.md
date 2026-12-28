# Miniature camera lens, 3 elements, 4.01 mm, f/2.43

- lens: US10031317B2/embodiment-9
- source: US10031317B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.01
- f_number: 2.43
- half_field_deg: 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly and
image capturing device". It has 3 elements and 6 aspheric surfaces. The focal length is 4.01 mm at
f/2.43, with a half field of 17.6 degrees.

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
- Half field: 17.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.413 | air | stop |
| 2 | 0.991 | 0.607 | 1.544 / 55.9 | element 1, asphere |
| 3 | -18.211 | 0.093 | air | asphere |
| 4 | -25.135 | 0.332 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.736 | 0.996 | air | asphere |
| 6 | -1.561 | 0.84 | 1.639 / 23.5 | element 3, asphere |
| 7 | -2.788 | 0.2 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.2 |  |
| 9 | infinity | 0.447 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.87841 | 5.4633E-02 | 3.9878E-01 | -1.2901E+00 | 2.2213E+00 | -1.355E+00 | 0 |
| 3 | -60.246 | 1.4282E-01 | -6.7128E-01 | 2.183E+00 | -3.3154E+00 | 1.7341E+00 | 0 |
| 4 | 16.867 | 2.0406E-01 | -7.7997E-01 | 3.1152E+00 | -6.0933E+00 | 4.3801E+00 | 0 |
| 5 | -89.899 | 2.1413E+00 | -1.5365E+01 | 9.6148E+01 | -3.4796E+02 | 6.6267E+02 | -4.8431E+02 |
| 6 | 1.7555 | -4.7461E-01 | 2.5681E+00 | -1.6837E+01 | 5.5943E+01 | -9.6482E+01 | 6.5636E+01 |
| 7 | -6.2658 | -2.5285E-01 | 2.5871E-01 | -6.1344E-01 | 8.2196E-01 | -5.8296E-01 | 1.6299E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.01 | mm | 0.016 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.75 | mm | 0.014 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.53 | mm | 0.0202 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.57 | mm | 0.0606 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
