# Camera lens, 6 elements, 0.96 mm

- lens: US9019634B2/example-9
- source: US9019634B2
- example: Example 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.96
- f_number: 2
- half_field_deg: 101.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 0.96 mm.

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
- Half field: 101.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.3662 | 1.0001 | 1.7725 / 49.6 | element 1 |
| 2 | 3.6065 | 2.32029 | air |  |
| 3 | -9.5917 | 1.00002 | 1.5339 / 55.9 | element 2, asphere |
| 4 | 1.7873 | 1.27677 | air | asphere |
| 5 | -15.1422 | 1.70001 | 1.6336 / 23.6 | element 3, asphere |
| 6 | -4.2122 | 0.5902 | air | asphere |
| 7 | infinity | 0.20001 | air | stop |
| 8 | 3.2246 | 1.5002 | 1.755 / 52.3 | element 4 |
| 9 | -3.0905 | 0.40417 | air |  |
| 10 | -2.3252 | 0.60198 | 1.9229 / 18.9 | element 5 |
| 11 | 7.7324 | 0.10004 | air |  |
| 12 | 2.9669 | 1.50009 | 1.5339 / 55.9 | element 6, asphere |
| 13 | -1.623 | 0.5 | air | asphere |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.09853 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 3 | -1 | 2.1903544E-02 | 9.6727507E-03 | 1.0674937E-03 | -2.9158835E-03 | -9.5875193E-06 | 1.4246576E-04 |
| 4 | -1 | 9.525082E-03 | 2.080613E-02 | 1.8030587E-02 | 8.6806552E-03 | -2.2082019E-03 | -5.8533254E-03 |
| 5 | -1 | 7.5782111E-03 | -8.8911589E-03 | 2.226278E-04 | 3.5323132E-03 | 1.5412693E-03 | -2.4255053E-03 |
| 6 | -1 | -1.9393557E-03 | 3.4367199E-03 | -4.6228391E-04 | 8.6633691E-06 | 3.6251208E-04 | 4.6002726E-04 |
| 12 | -1 | -2.6854927E-02 | -5.6169777E-03 | 6.0156642E-03 | 3.1427576E-03 | 5.1579764E-04 | 1.3158408E-04 |
| 13 | -1 | -1.7193117E-03 | 3.0532502E-02 | 1.3430953E-03 | -3.2534905E-03 | 1.6226469E-04 | 3.5194545E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.96 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.9 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
