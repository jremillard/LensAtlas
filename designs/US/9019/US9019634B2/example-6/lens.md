# Camera lens, 6 elements, 0.8 mm

- lens: US9019634B2/example-6
- source: US9019634B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.8
- f_number: 2
- half_field_deg: 102.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 0.8 mm.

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
- Half field: 102.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.1382 | 1.23319 | 1.8348 / 42.7 | element 1 |
| 2 | 4.1198 | 2.14134 | air |  |
| 3 | 4.9385 | 1.00001 | 1.5339 / 55.9 | element 2, asphere |
| 4 | 0.9023 | 1.8572 | air | asphere |
| 5 | -14.5206 | 1.50018 | 1.614 / 25.5 | element 3, asphere |
| 6 | -4.4649 | 0.93804 | air | asphere |
| 7 | infinity | 0.20001 | air | stop |
| 8 | 4.0011 | 1.5002 | 1.755 / 52.3 | element 4 |
| 9 | -3.2146 | 0.40407 | air |  |
| 10 | -2.6843 | 0.60196 | 1.9229 / 18.9 | element 5 |
| 11 | 55.2372 | 0.10004 | air |  |
| 12 | 3.3034 | 1.56644 | 1.5339 / 55.9 | element 6, asphere |
| 13 | -2.0245 | 0.5 | air | asphere |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.20833 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 3 | -1 | 3.5767133E-02 | 4.7573447E-03 | -1.388839E-03 | -2.1075877E-03 | -7.2502444E-04 | 2.7290721E-04 |
| 4 | -1 | 8.9794224E-03 | 5.7195254E-02 | 1.0851729E-02 | 3.2638339E-03 | -4.7171889E-03 | -6.9315691E-03 |
| 5 | -1 | 9.2741708E-03 | -7.0175313E-03 | -2.5264498E-04 | 3.1650013E-03 | 1.6740932E-03 | -1.5873107E-03 |
| 6 | -1 | -6.6050291E-03 | 4.9265978E-03 | -6.2555321E-04 | -2.1398532E-03 | -1.2823966E-04 | 1.1571347E-03 |
| 12 | -1 | 5.7360652E-03 | -1.516684E-03 | -2.629928E-04 | 8.6551905E-04 | 4.5739198E-04 | -3.5735299E-04 |
| 13 | -1 | 3.0949784E-02 | 2.482873E-02 | 6.2369612E-03 | 6.2999431E-05 | -1.3182863E-03 | -2.8928602E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.8 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
