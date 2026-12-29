# Camera lens, 6 elements, 9.87 mm

- lens: US9753256B2/example-11
- source: US9753256B2
- example: Example 11, TABLE-US-00011 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.87
- f_number: 1.6
- half_field_deg: 16.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 2 aspheric surfaces. The focal length is 9.87 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.3238 | 1.70002 | 1.5891 / 61.1 | element 1 |
| 2 | 5.5988 | 1.50007 | air |  |
| 3 | -5000.1 | 2.25042 | 1.618 / 63.3 | element 2 |
| 4 | -13.036 | 0.10001 | air |  |
| 5 | 5.4663 | 2.50046 | 1.8061 / 40.9 | element 3, asphere |
| 6 | 15.2528 | 0.70092 | air | asphere |
| 7 | infinity | 0.29998 | air | stop |
| 8 | -68.2671 | 0.70019 | 1.9229 / 18.9 | element 4 |
| 9 | 5.3069 | 0.80022 | air |  |
| 10 | -12.0037 | 2.90042 | 1.883 / 40.8 | element 5 |
| 11 | -7.0314 | 0.10004 | air |  |
| 12 | 8.2763 | 2.29998 | 1.618 / 63.3 | element 6 |
| 13 | -80 | 5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.23314 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 5 | -1 | -7.331349E-04 | 1.9417616E-03 | -1.021513E-03 | 4.998467E-04 | -1.2703749E-04 | 1.4913582E-05 |
| 6 | -1 | -1.7675754E-03 | 3.2721791E-03 | -3.3779271E-03 | 1.7785016E-03 | -4.8776398E-04 | 5.7019364E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.87 | mm | 0.0395 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
