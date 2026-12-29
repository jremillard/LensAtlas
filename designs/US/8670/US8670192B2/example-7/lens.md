# Camera lens, 5 elements, 4.91 mm

- lens: US8670192B2/example-7
- source: US8670192B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.91
- f_number: 1.8
- half_field_deg: 26.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements and 6 aspheric surfaces. The focal length is 4.91 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.3012 | 1.196 | 1.6228 / 57.1 | element 1 |
| 2 | 3.3097 | 1.2988 | air |  |
| 3 | 5.2743 | 3.4851 | 1.804 / 46.6 | element 2 |
| 4 | -7.7963 | 0.772 | air |  |
| 5 | infinity | 1.9123 | air | stop |
| 6 | -2.4768 | 0.7 | 1.61396 / 25.5 | element 3, asphere |
| 7 | 6.4983 | 0.15 | air | asphere |
| 8 | 3.4756 | 1.5959 | 1.53389 / 56 | element 4, asphere |
| 9 | -23.866 | 0.2 | air | asphere |
| 10 | 3.0156 | 1.6 | 1.53389 / 56 | element 5, asphere |
| 11 | -17 | 4 | air | asphere |
| 12 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.6168 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 1.8060422E-02 | 4.3920273E-03 | -4.4064162E-03 | -1.4913778E-03 | -7.2171899E-05 | 1.7712384E-04 | 2.7234499E-05 |
| 7 | -1 | 1.2342086E-02 | -5.0550314E-03 | -2.3265026E-03 | -8.3807177E-04 | -1.6877145E-04 | -1.0984769E-05 | 7.7273291E-05 |
| 8 | -4.1504 | -1.7718615E-03 | 2.7619887E-03 | -1.1632161E-04 | -2.7228007E-05 | -1.0536088E-06 | 3.2548557E-06 | -6.8527398E-06 |
| 9 | -6.247 | -1.9154239E-02 | 1.8201555E-03 | 5.2807537E-06 | -8.3870612E-06 | 1.4996534E-04 | 1.2553928E-04 | 0 |
| 10 | -1 | -1.1200433E-02 | -1.9629633E-03 | -2.4476728E-04 | 1.8593513E-05 | 1.1328883E-04 | 3.0560554E-05 | 0 |
| 11 | -1 | 1.2080429E-02 | 1.827807E-03 | -3.5937889E-04 | -3.874475E-04 | -4.2254006E-05 | 9.5125218E-05 | 0 |

| surface | A10 |
|---|---|
| 6 | -7.9861424E-05 |
| 7 | -1.4400348E-05 |
| 8 | 8.874211E-06 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.91 | mm | 0.0196 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
