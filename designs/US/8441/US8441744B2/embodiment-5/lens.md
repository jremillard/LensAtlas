# Miniature camera lens, 4 elements, 4.27 mm, f/2.85

- lens: US8441744B2/embodiment-5
- source: US8441744B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.27
- f_number: 2.85
- half_field_deg: 33.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image system". It has
4 elements and 8 aspheric surfaces. The focal length is 4.27 mm at f/2.85, with a half field of 33.2
degrees.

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
- Half field: 33.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.138 | air | stop |
| 2 | 1.5184 | 0.449 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.2196 | 0.09 | air | asphere |
| 4 | 5.8119 | 0.332 | 1.544 / 55.9 | element 2, asphere |
| 5 | -11.8053 | 0.353 | air | asphere |
| 6 | -1.27439 | 0.628 | 1.634 / 23.8 | element 3, asphere |
| 7 | -2.13008 | 0.7 | air | asphere |
| 8 | 2.77581 | 0.909 | 1.535 / 56.3 | element 4, asphere |
| 9 | 1.95226 | 0.8 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.411 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.828489 | -4.17232E-03 | -1.1644E-02 | 6.1337E-02 | -3.20118E-01 | 1.92449E-01 | 1.38137E-01 | -3.34711E-01 |
| 3 | 20.434 | -2.81536E-01 | -7.35904E-02 | 4.21295E-01 | -3.45768E-01 | -1.98551E-01 | -9.4365E-02 | 1.98731E-01 |
| 4 | -1 | -3.48322E-01 | 1.47661E-01 | 4.60434E-01 | -6.15996E-02 | -1.7986E-01 | -5.27306E-01 | 6.02797E-01 |
| 5 | -1 | -2.4878E-01 | 1.33934E-01 | 4.66328E-01 | -6.39847E-01 | 4.08078E-01 | 1.44378E-02 | -2.11255E-01 |
| 6 | -5.60155 | -5.33441E-01 | 7.52222E-01 | -3.60267E-01 | -1.56123E-01 | 1.30741E-01 | 1.72701E-01 | -3.3754E-01 |
| 7 | -0.232323 | -1.07852E-01 | 2.56341E-01 | -1.12998E-01 | 7.62418E-02 | -2.08037E-02 | -3.71884E-02 | 2.25213E-02 |
| 8 | -22.4342 | -1.34865E-01 | 5.5626E-02 | -1.13877E-02 | 2.05673E-04 | -1.00536E-04 | -9.93958E-05 | 5.34325E-05 |
| 9 | -9.49079 | -7.27123E-02 | 2.21117E-02 | -5.30168E-03 | 5.83271E-04 | -1.09477E-05 | -6.60455E-06 | 3.5332E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.27 | mm | 0.0171 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.12 | mm | 0.033 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.21 | mm | 0.0577 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7 | mm | 0.056 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -20 | mm | 0.16 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
