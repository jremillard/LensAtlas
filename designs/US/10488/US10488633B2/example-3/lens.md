# Miniature camera lens, 5 elements, 7.101 mm, f/2.4

- lens: US10488633B2/example-3
- source: US10488633B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.101
- f_number: 2.4
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Nikon Corporation from the patent "Imaging lens and image capturing
device". It has 5 elements and 10 aspheric surfaces. The focal length is 7.101 mm at f/2.4, with a
half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -32.46033, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 3.24518 | 1.32416 | 1.535 / 55.73 | element 1, asphere |
| 3 | -16.18366 | 0.1 | air | asphere |
| 4 | -17.5247 | 0.6 | 1.6397 / 23.52 | element 2, asphere |
| 5 | 9.48933 | 0.40329 | air | asphere |
| 6 | 36.27256 | 1.09543 | 1.535 / 55.73 | element 3, asphere |
| 7 | 448.54174 | 0.64984 | air | asphere |
| 8 | 4.32994 | 1.00984 | 1.535 / 55.73 | element 4, asphere |
| 9 | 4.17204 | 0.97554 | air | asphere |
| 10 | 6.99096 | 1.51991 | 1.535 / 55.73 | element 5, asphere |
| 11 | 5.03712 | 0.24904 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.17 |  |
| 13 | infinity | 0.6779 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -3.190306E-03 | -8.734789E-04 | -4.006341E-04 | 5.406107E-05 | -3.323754E-05 | 0 |
| 3 | 0 | -8.88136E-03 | -2.713028E-03 | 1.810032E-03 | -6.435194E-04 | 6.024266E-05 | 0 |
| 4 | 0 | 4.420451E-03 | -6.041313E-04 | 1.610821E-03 | -3.174168E-04 | 0 | 0 |
| 5 | 0 | 8.598132E-03 | 2.17834E-03 | -3.110514E-04 | 3.38668E-04 | -3.255405E-05 | 0 |
| 6 | 0 | -1.186747E-02 | 1.115319E-03 | 4.477797E-05 | -2.651464E-04 | 1.114649E-04 | 0 |
| 7 | 42915.618794 | -1.971404E-02 | 4.067804E-03 | -8.099559E-04 | 7.672372E-05 | 2.816204E-06 | 0 |
| 8 | 0 | -2.6378E-02 | 3.032531E-03 | -3.215881E-04 | 5.048892E-06 | 7.033046E-07 | 0 |
| 9 | -0.766243 | -2.231013E-02 | 3.009574E-03 | -2.938002E-04 | 1.738836E-05 | -5.002018E-07 | 4.170065E-09 |
| 10 | 0 | -2.147054E-02 | 8.977322E-04 | 3.041425E-05 | -1.96042E-06 | 8.202088E-09 | -8.301703E-11 |
| 11 | 0 | -1.451709E-02 | 7.214662E-04 | -2.324613E-05 | -2.796618E-08 | 5.138298E-09 | 9.081993E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.101 | mm | 0.0284 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.5 deg | 5.6 | mm | 0.112 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, curved
  image surface.
