# Camera lens, 4 elements, 6.43 mm, f/2.6

- lens: US10295799B2/example-13
- source: US10295799B2
- example: Example 13, TABLE-US-00025 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.43
- f_number: 2.6
- half_field_deg: 28.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD. from the patent "Imaging lens and
imaging apparatus". It has 4 elements and 4 aspheric surfaces. The focal length is 6.43 mm at f/2.6,
with a half field of 28.2 degrees.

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
- Half field: 28.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.3187 | 3 | 2.001 / 29.13 | element 1 |
| 2 | infinity | 0.4 | air |  |
| 3 | -4.8536 | 0.8 | 1.6336 / 23.61 | element 2, asphere |
| 4 | 4.1006 | 0.3815 | air | asphere |
| 5 | infinity | 0.45 | air | stop |
| 6 | 16.2547 | 2.8 | 1.53114 / 55.44 | element 3, asphere |
| 7 | -3.5571 | 0.2 | air | asphere |
| 8 | 9.2079 | 2 | 1.7725 / 49.6 | element 4 |
| 9 | infinity | 0.2 | air |  |
| 10 | infinity | 1 | 1.5168 / 64.2 |  |
| 11 | infinity | 4.7255 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 3 | -1 | 2.2741981E-03 | 1.3529127E-03 | 1.8968717E-03 | -2.9727994E-04 | -8.6087094E-05 | -1.1924552E-05 |
| 4 | -1 | 1.9896045E-02 | -6.6606611E-02 | 1.2421884E-01 | -1.1541948E-01 | 5.6800325E-02 | -1.1180052E-02 |
| 6 | -1 | -2.4111549E-02 | 8.7255257E-02 | -1.7725113E-01 | 1.7200482E-01 | -8.2735017E-02 | 1.5572438E-02 |
| 7 | -1 | -1.0681893E-02 | 1.8488144E-02 | -2.3338267E-02 | 1.1533534E-02 | -2.6925309E-03 | 1.5499083E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.43 | mm | 0.0257 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
