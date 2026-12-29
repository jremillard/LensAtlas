# Camera lens, 6 elements, 0.8 mm

- lens: US9019634B2/example-5
- source: US9019634B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.8
- f_number: 2
- half_field_deg: 101.1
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
- Half field: 101.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.292 | 1.0001 | 1.7725 / 49.6 | element 1 |
| 2 | 3.4283 | 2.29671 | air |  |
| 3 | -12.69 | 1.00002 | 1.5339 / 55.9 | element 2, asphere |
| 4 | 1.1175 | 1.44071 | air | asphere |
| 5 | 12.729 | 1.70001 | 1.614 / 25.5 | element 3, asphere |
| 6 | -6.0091 | 0.97245 | air | asphere |
| 7 | infinity | 0.20001 | air | stop |
| 8 | 4.064 | 1.58288 | 1.755 / 52.3 | element 4 |
| 9 | -3.3251 | 0.41197 | air |  |
| 10 | -2.8664 | 0.60212 | 1.9229 / 18.9 | element 5 |
| 11 | 11.4601 | 0.10004 | air |  |
| 12 | 2.7559 | 1.51327 | 1.5339 / 55.9 | element 6, asphere |
| 13 | -2.0718 | 0.5 | air | asphere |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.4108 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 3 | -1 | 3.643916E-02 | 1.520542E-03 | -1.5869927E-03 | -7.4041968E-04 | -2.3121409E-04 | 1.0711704E-04 |
| 4 | -1 | 1.0397204E-03 | 3.5459035E-02 | 1.1221998E-02 | 8.0430069E-04 | -2.5624775E-03 | -2.9953419E-03 |
| 5 | -1 | 2.2021753E-03 | 3.1903225E-03 | 1.4680107E-03 | 4.1097489E-04 | -1.0872744E-04 | -3.5401918E-04 |
| 6 | -1 | 2.7203228E-03 | -3.0250466E-04 | -1.5782089E-03 | -7.3104029E-04 | 3.1495283E-04 | 9.314649E-04 |
| 12 | -1 | -1.4097279E-02 | 1.6998102E-03 | 2.7475822E-03 | 1.4708821E-03 | 4.1535737E-04 | -6.7314304E-05 |
| 13 | -1 | -2.8468327E-03 | 2.1065897E-02 | 1.0101608E-02 | 3.1517777E-03 | 3.7552387E-04 | -3.5028229E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.8 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.2 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
