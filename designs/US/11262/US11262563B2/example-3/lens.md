# Camera lens, 8 elements, 23.67 mm, f/2.06

- lens: US11262563B2/example-3
- source: US11262563B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.67
- f_number: 2.06
- half_field_deg: 30.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 4 aspheric surfaces. The focal length is 23.67 mm at f/2.06, with a half field of 30.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.74042 | 0.53 | 1.74077 / 27.79 | element 1 |
| 2 | 13.06075 | 2.4 | 1.883 / 39.22 | element 2 |
| 3 | 58.74897 | 1.8 | air |  |
| 4 | infinity | 6.886 | air | stop |
| 5 | -11.08523 | 0.52 | 1.76182 / 26.52 | element 3 |
| 6 | 27.36529 | 3.8 | 1.883 / 39.22 | element 4 |
| 7 | -18.25742 | 0.2 | air |  |
| 8 | 39.9809 | 5 | 1.8061 / 40.73 | element 5, asphere |
| 9 | -24.10765 | 1.252 | air | asphere |
| 10 | -107.61836 | 2.57 | 1.5176 / 63.5 | element 6, asphere |
| 11 | -360.42011 | 5.438 | air | asphere |
| 12 | -11.83321 | 0.61 | 1.62588 / 35.7 | element 7 |
| 13 | -104.66423 | 0.15 | air |  |
| 14 | 77.02833 | 1.85 | 1.762 / 40.1 | element 8 |
| 15 | infinity | 3.203 | air |  |
| 16 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 8 | 0 | -6.1075244E-06 | -2.3956172E-09 | -9.6168237E-10 | -5.6017673E-12 | -4.9653673E-14 | -6.5135868E-16 | 5.3856444E-18 |
| 9 | 0 | 4.3548047E-05 | -8.6764879E-08 | -1.957976E-11 | -8.2242257E-12 | -5.1101334E-14 | -1.2916471E-16 | 4.1126898E-18 |
| 10 | 0 | 8.1886493E-05 | 2.4228543E-07 | 1.1286575E-09 | 7.5974704E-12 | 4.4542992E-14 | 1.8573354E-16 | -5.6130094E-19 |
| 11 | 0 | 4.4600956E-05 | 8.6113251E-08 | 1.8201452E-09 | 5.6895575E-12 | 2.7631387E-14 | 4.7971052E-16 | 6.3299884E-18 |

| surface | A18 | A20 |
|---|---|---|
| 8 | -1.6111486E-19 | -2.8157439E-21 |
| 9 | -3.1680231E-19 | 3.8546092E-22 |
| 10 | -1.4764204E-21 | -4.8611564E-22 |
| 11 | 4.264506E-20 | -1.5732072E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.67 | mm | 0.0947 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.56 | mm | 0.0182 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 30.6 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 5.61038). The patent means something else, or the number was misread.
