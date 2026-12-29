# Camera lens, 5 elements, 4.63 mm

- lens: US9753248B2/example-6
- source: US9753248B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.63
- f_number: 1.9
- half_field_deg: 27.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements and 4 aspheric surfaces. The focal length is 4.63 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.9764 | 1.15 | 1.755 / 52.3 | element 1 |
| 2 | 3.0503 | 2.17 | air |  |
| 3 | 7.518 | 3.9 | 1.83481 / 42.7 | element 2 |
| 4 | -6.2318 | -0.1 | air |  |
| 5 | infinity | 2.02 | air | stop |
| 6 | -2.4707 | 0.74 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 6.493 | 0.15 | air | asphere |
| 8 | 4.244 | 1.76 | 1.53114 / 55.4 | element 4, asphere |
| 9 | -6.0476 | 0.27 | air | conic |
| 10 | 3.7628 | 1.78 | 1.53114 / 55.4 | element 5, asphere |
| 11 | infinity | 3.5 | air |  |
| 12 | infinity | 1.4 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.9056 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | -4.9586569E-03 | 1.0823754E-02 | 6.1268923E-04 | -1.0396025E-03 | -2.584586E-04 | 1.0907008E-04 | 5.6917496E-05 |
| 7 | -1 | -1.5362872E-02 | -3.1531385E-04 | 2.2613884E-03 | -2.3044412E-04 | -1.3816268E-05 | -1.5623971E-04 | 7.7273291E-05 |
| 8 | -4.1504 | -1.1550375E-02 | 4.9063863E-03 | -3.8403142E-04 | -2.1218225E-04 | -9.9440351E-05 | 1.7576244E-05 | 4.9050452E-05 |
| 9 | 1.0314934 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | -1 | -7.1794512E-04 | -7.6284543E-03 | 1.076366E-03 | 2.7782644E-04 | -1.2290478E-04 | 1.590593E-05 | 0 |

| surface | A10 |
|---|---|
| 6 | -3.7765952E-05 |
| 7 | -1.4400348E-05 |
| 8 | -1.6379459E-05 |
| 9 | 0 |
| 10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
