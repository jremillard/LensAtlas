# Wide-angle lens, 15 elements, 24.255 mm, f/2.57

- lens: US12754396B2/example-4
- source: US12754396B2
- example: Example 4, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.255
- f_number: 2.57
- half_field_deg: 49.45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging
optical system, image capture device, and camera system". It has 15 elements and 8 aspheric
surfaces. The focal length is 24.255 mm at f/2.57, with a half field of 49.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.451 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.2175 | 1.5 | 1.72916 / 54.7 | element 1 |
| 2 | 16.706 | 5.6016 | air |  |
| 3 | 25.2846 | 1.5 | 1.4971 / 81.6 | element 2, asphere |
| 4 | 16.51 | 8.8149 | air | asphere |
| 5 | -65.43 | 3 | 1.497 / 81.6 | element 3 |
| 6 | 32.4648 | 0.01 | 1.56732 / 42.8 | element 4 |
| 7 | 32.4648 | 10 | 1.85883 / 30 | element 5 |
| 8 | -145.8206 | 4.5172 | air |  |
| 9 | -32.8229 | 1.3858 | 1.92119 / 24 | element 6 |
| 10 | 69.9332 | 0.3 | air |  |
| 11 | 30.262 | 10 | 1.81055 / 41.1 | element 7, asphere |
| 12 | -66.5662 | 0.3 | air | asphere |
| 13 | 32.6277 | 1.2 | 1.8061 / 40.7 | element 8 |
| 14 | 16.9507 | 0.01 | 1.56732 / 42.8 | element 9 |
| 15 | 16.9507 | 7.6424 | 1.55032 / 75.5 | element 10 |
| 16 | -26.4613 | 0.3 | air |  |
| 17 | infinity | 3.1438 | air | stop |
| 18 | 119.7767 | 3.7752 | 1.98612 / 16.5 | element 11 |
| 19 | -95.9408 | 0.5075 | air |  |
| 20 | -68.0151 | 1.1013 | 1.68948 / 31 | element 12, asphere |
| 21 | 30.4434 | 11.8047 | air | asphere |
| 22 | 87.4337 | 7.5669 | 1.5941 / 60.5 | element 13 |
| 23 | -31.7284 | 6.3842 | air |  |
| 24 | -46.2888 | 1.9279 | 1.85451 / 25.2 | element 14 |
| 25 | 79.5184 | 0.6012 | air |  |
| 26 | 78.5429 | 4.4518 | 1.4971 / 81.6 | element 15, asphere |
| 27 | -67.0714 | 15.8 | air | asphere |
| 28 | infinity | 1.8 | 1.5168 / 64.2 |  |
| 29 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 5.83677E-05 | -2.93952E-07 | 1.06406E-09 | -1.59274E-12 | 0 |
| 4 | 0 | 4.78445E-05 | -3.0256E-07 | -2.30155E-11 | 4.95412E-12 | -2.17819E-14 |
| 11 | 0 | 2.93102E-06 | 2.75435E-08 | 1.13087E-10 | -1.09135E-12 | 2.59004E-15 |
| 12 | 0 | 2.34937E-05 | 3.85095E-08 | 2.95715E-10 | -1.44959E-12 | 2.89494E-15 |
| 20 | 0 | -3.60797E-06 | 6.21816E-08 | -4.83458E-10 | 1.66761E-12 | 0 |
| 21 | 0 | -1.22726E-06 | 5.64417E-08 | -4.0715E-10 | 1.11307E-12 | 0 |
| 26 | 0 | -3.02665E-06 | -9.2228E-09 | 6.25652E-11 | -1.62711E-13 | 0 |
| 27 | 0 | 1.58645E-05 | -1.12292E-08 | 7.05748E-11 | -1.5705E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.2547 | mm | 0.097 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 19.1 | mm | 0.0764 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.451 deg | 27.5 | mm | 0.55 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
