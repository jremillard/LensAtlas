# Infrared lens, 6 elements, 1.8 mm, f/1.6

- lens: US10228535B2/embodiment-5
- source: US10228535B2
- example: Embodiment 5, TABLE-US-00009 in text.md
- type: infrared lens
- elements: 6
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- f_number: 1.6
- half_field_deg: 53
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens assembly,
image capturing unit and electronic device". It has 6 elements and 4 aspheric surfaces. The focal
length is 1.8 mm at f/1.6, with a half field of 53 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 53.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.451 | 1.339 | 1.816 / 23.8 | element 1 |
| 2 | 2.754 | 2.083 | air |  |
| 3 | -3.175 | 0.8 | 1.535 / 56 | element 2, asphere |
| 4 | 18.946 | 0.431 | air | asphere |
| 5 | 7.386 | 0.939 | 1.634 / 20.4 | element 3, asphere |
| 6 | -56.987 | 0.159 | air | asphere |
| 7 | -23.73 | 3.693 | 1.816 / 23.8 | element 4 |
| 8 | -3.498 | 0.509 | air |  |
| 9 | infinity | 0.869 | air | stop |
| 10 | 5.703 | 2.568 | 1.787 / 46.5 | element 5 |
| 11 | -4.833 | 0.209 | air |  |
| 12 | -3.157 | 0.6 | 1.816 / 23.8 | element 6 |
| 13 | -6.844 | 0.5 | air |  |
| 14 | infinity | 0.4 | 1.508 / 64.2 |  |
| 15 | infinity | 0.901 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 4.0626E-02 | -3.7954E-03 | 2.5743E-04 | 1.4405E-06 | 9.8499E-15 | 1.0566E-16 | 3.4398E-19 |
| 4 | 0 | -1.334E-02 | 1.8553E-02 | -5.2398E-03 | 4.0055E-04 | -7.7699E-16 | -1.515E-18 | -4.8026E-19 |
| 5 | -3.6345 | -5.7267E-02 | 2.3052E-02 | -6.6822E-03 | 6.6546E-04 | 6.0021E-18 | -3.4796E-21 | 1.1752E-22 |
| 6 | -30 | -7.9164E-03 | 1.0448E-02 | -2.9067E-03 | 6.1688E-04 | 2.099E-18 | 1.9213E-20 | 2.7824E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.03 | mm | 0.0562 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.02 | mm | 0.0402 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.38 | mm | 0.083 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.65 | mm | 0.0372 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.72 | mm | 0.0298 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.75 | mm | 0.062 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
