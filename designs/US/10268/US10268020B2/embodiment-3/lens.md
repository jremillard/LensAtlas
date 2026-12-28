# Wide-angle lens, 5 elements, 3.498 mm, f/1.8

- lens: US10268020B2/embodiment-3
- source: US10268020B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.498
- f_number: 1.8
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 5 elements and 4 aspheric surfaces. The focal length is 3.498 mm at f/1.8,
with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.9347697 | 17.76 | 1.517 / 64.2 | element 1 |
| 2 | 8.954577676 | 4.124 | air |  |
| 3 | -51.37081776 | 1.497 | 1.497 / 81.61 | element 2 |
| 4 | 6.298648331 | 10.955 | air |  |
| 5 | 9.750645536 | 6.643 | 1.565 / 58 | element 3, asphere |
| 6 | -12.03407742 | -0.336 | air | asphere |
| 7 | infinity | 1.465 | air | stop |
| 8 | 6.963791769 | 2.544 | 1.497 / 81.61 | element 4 |
| 9 | -7.745456258 | 0.059 | air |  |
| 10 | -16.99592341 | 0.875 | 1.661 / 20.4 | element 5, asphere |
| 11 | 11.44332153 | 1 | air | asphere |
| 12 | infinity | 0.85 | 1.517 / 64.13 |  |
| 13 | infinity | 5.021 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -2.278673 | -1.872399E-04 | -5.297212E-06 | -4.020599E-07 | 1.384875E-08 |
| 6 | 2.526516 | 1.095907E-04 | -2.400002E-07 | 3.962028E-07 | 1.978191E-08 |
| 10 | -40.68333 | -1.471334E-03 | -1.082003E-05 | -2.957723E-07 | -3.201394E-08 |
| 11 | 8.012238 | 8.278217E-04 | -1.050636E-04 | 8.047023E-06 | -6.068622E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4983 | mm | 0.014 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -20.13 | mm | 0.161 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.17 | mm | 0.0894 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.68 | mm | 0.0854 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.81 | mm | 0.0625 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.13 | mm | 0.081 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -10.221): the patent's reference wavelength is 555 nm,
  the table's indices are d-line; about 1% difference for this high-dispersion element.
