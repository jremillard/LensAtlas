# Miniature camera lens, 5 elements, 3.23 mm

- lens: US9170403B2/example-3
- source: US9170403B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.23
- f_number: 2.2
- half_field_deg: 43.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.23 mm.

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
- Half field: 43.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.099 | air | stop |
| 2 | 1.60469 | 0.323 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 4.86848 | 0.288 | air | asphere |
| 4 | 19.00971 | 0.3 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 3.43603 | 0.15 | air | asphere |
| 6 | 2.22708 | 0.341 | 1.53391 / 55.89 | element 3, asphere |
| 7 | 2.12722 | 0.196 | air | asphere |
| 8 | 4.56927 | 0.442 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -2.32833 | 0.709 | air | asphere |
| 10 | 1.98684 | 0.457 | 1.53391 / 55.89 | element 5, asphere |
| 11 | 0.88863 | 0.6 | air | asphere |
| 12 | infinity | 0.11 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.145 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.194794 | -2.3294E-02 | 1.99905E-01 | -1.02452E+00 | 2.91865E+00 | -4.91667E+00 | 4.32149E+00 | -1.39594E+00 |
| 3 | 20.3278 | -2.52638E-03 | -7.38517E-02 | -5.90168E-02 | -1.922E-01 | 7.31501E-01 | -1.12933E+00 | 5.08727E-01 |
| 4 | 0 | 5.76429E-02 | -9.9784E-01 | 4.42409E+00 | -1.33623E+01 | 2.31639E+01 | -2.23552E+01 | 1.03554E+01 |
| 5 | -24.6126 | 8.76741E-02 | -1.08614E+00 | 3.4579E+00 | -7.0143E+00 | 9.04765E+00 | -7.39621E+00 | 3.71026E+00 |
| 6 | -16.0455 | -1.8312E-02 | -2.99068E-01 | -1.87789E-01 | 2.60819E+00 | -5.46112E+00 | 5.01006E+00 | -1.9164E+00 |
| 7 | 0 | -1.76029E-01 | 4.36336E-01 | -2.99782E+00 | 7.53748E+00 | -1.02299E+01 | 7.91017E+00 | -3.4643E+00 |
| 8 | 7.04382 | -1.35165E-02 | -3.93822E-01 | 9.1379E-01 | -1.76002E+00 | 2.32915E+00 | -1.71437E+00 | 4.97132E-01 |
| 9 | -6.25878 | -2.67665E-02 | -8.47478E-02 | -2.85731E-01 | 1.14541E+00 | -1.79052E+00 | 1.59889E+00 | -7.24908E-01 |
| 10 | -3.08434 | 5.01469E-02 | -8.96038E-01 | 6.53182E-01 | -4.65284E-02 | -1.47829E-01 | 1.03363E-01 | -3.36665E-02 |
| 11 | -4.47845 | 7.56272E-02 | -5.06691E-01 | 5.00121E-01 | -1.96608E-01 | -4.21154E-03 | 3.12887E-02 | -1.04128E-02 |

| surface | A10 |
|---|---|
| 2 | -3.22121E-01 |
| 3 | -9.54592E-02 |
| 4 | -1.3502E+00 |
| 5 | -8.61797E-01 |
| 6 | 1.7142E-01 |
| 7 | 7.05603E-01 |
| 8 | -7.93176E-03 |
| 9 | 1.2547E-01 |
| 10 | 4.29159E-03 |
| 11 | 1.12898E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.23 | mm | 0.0129 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.82 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
