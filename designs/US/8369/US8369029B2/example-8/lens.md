# Miniature camera lens, 5 elements, 4.40 mm, f/2.88

- lens: US8369029B2/example-8
- source: US8369029B2
- example: Example 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 4.40
- f_number: 2.88
- half_field_deg: 32.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.40 mm at f/2.88, with a
half field of 32.6 degrees. The table gives it focused at infinity and at 1 near distance.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.6 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d3 |
|---|---|---|
| 1 | infinity | 0.2 |
| 2 | 100 | 0.282 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.114 | air | stop |
| 2 | 2.046520 | 0.725 | 1.544 / 55.9 | element 1, asphere |
| 3 | -7.455006 | d3 | air | asphere |
| 4 | -9.950006 | 0.579 | 1.634 / 23.8 | element 2, asphere |
| 5 | 5.603143 | 0.505 | air | asphere |
| 6 | -12.307808 | 0.28 | 1.634 / 23.8 | element 3, asphere |
| 7 | -18.895367 | 0.157 | air | asphere |
| 8 | -2.865453 | 0.559 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.029227 | 0.351 | air | asphere |
| 10 | -4.709997 | 0.586 | 1.530 / 55.8 | element 5, asphere |
| 11 | 1.723928 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 | filter or cover glass |
| 13 | infinity | 0.349 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.54227E+01 | 1.91584E-01 | -2.34673E-01 | 1.88246E-01 | -1.77754E-01 | 2.63695E-01 | -2.18328E-01 |
| 3 | -1E+00 | -2.32165E-02 | 3.43574E-02 | -2.43391E-01 | 3.8967E-01 | -2.01824E-01 | -5.61745E-02 |
| 4 | 1.97618E+01 | 2.91488E-02 | -8.66789E-02 | 3.12916E-01 | -8.91055E-01 | 1.274E+00 | -6.78225E-01 |
| 5 | 2.54719E+01 | 2.56688E-02 | -6.44951E-02 | 1.2541E-01 | -3.2376E-01 | 3.76869E-01 | -1.6067E-01 |
| 6 | -3.04936E+01 | -8.81856E-02 | -1.69095E-01 | 3.99047E-01 | -4.54874E-01 | 1.81119E-01 | 0 |
| 7 | 0 | -9.9307E-02 | -1.0118E-01 | 1.26019E-01 | -6.45055E-02 | 1.92577E-02 | 0 |
| 8 | 3.28243E+00 | 2.32026E-02 | 4.15662E-02 | -2.08361E-01 | 3.12178E-01 | -1.69602E-01 | 3.27036E-02 |
| 9 | -3.71673E+00 | -9.27984E-02 | 1.32959E-01 | -1.14528E-01 | 6.69665E-02 | -1.758E-02 | 1.39855E-03 |
| 10 | -6.61341E+01 | -1.55393E-02 | -2.92895E-02 | 1.22422E-02 | -7.75596E-04 | -2.07881E-04 | 2.30582E-05 |
| 11 | -9.77742E+00 | -4.51794E-02 | 1.23446E-02 | -5.69898E-03 | 1.53689E-03 | -2.1161E-04 | 1.13274E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.40 | mm | 0.0176 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 4.28 | mm | 0.0171 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The first lens element moves for focusing. The table gives the two printed settings, an object at
  infinity and one at 100 mm. An earlier version of this file had the space of the near setting with
  an object at infinity, and 1 taken off the conic constants to bring the rays together. With both
  as printed the rays meet within a few micrometers.
