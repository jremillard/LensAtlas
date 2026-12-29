# Camera lens, 5 elements, 4.66 mm

- lens: US8670192B2/example-8
- source: US8670192B2
- example: Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.66
- f_number: 1.8
- half_field_deg: 27.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements and 6 aspheric surfaces. The focal length is 4.66 mm.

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
- Half field: 27.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.7105 | 1.196 | 1.58913 / 61.1 | element 1 |
| 2 | 3.4595 | 1.5072 | air |  |
| 3 | 6.2206 | 3.4854 | 1.804 / 46.6 | element 2 |
| 4 | -6.9826 | 0.4027 | air |  |
| 5 | infinity | 1.9496 | air | stop |
| 6 | -2.7201 | 0.7 | 1.6515 / 20.5 | element 3, asphere |
| 7 | 7.2202 | 0.15 | air | asphere |
| 8 | 4.2415 | 1.6794 | 1.53389 / 56 | element 4, asphere |
| 9 | -6.7453 | 0.2 | air | asphere |
| 10 | 4.1135 | 1.6 | 1.53389 / 56 | element 5, asphere |
| 11 | -17.0571 | 4 | air | asphere |
| 12 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.8564 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 4.0043442E-03 | -2.3526472E-03 | -2.5837156E-04 | 3.767028E-05 | 3.9400951E-05 | 6.8376618E-06 | -4.6108111E-05 |
| 7 | -1 | -6.5481554E-03 | -2.0769373E-03 | -6.4260934E-04 | -5.3767222E-05 | -8.0366851E-06 | -1.8259486E-04 | 7.7273291E-05 |
| 8 | -4.1504 | 4.6355685E-04 | 3.338041E-03 | 1.9186304E-05 | -4.661979E-05 | -1.714652E-05 | 5.433795E-07 | -1.2618301E-05 |
| 9 | -6.247 | -2.7742716E-03 | 1.260309E-03 | 8.1429602E-05 | 2.731858E-04 | 7.0379162E-05 | 5.3922487E-05 | 0 |
| 10 | -1 | -5.8996603E-03 | -9.1067721E-04 | -8.0206423E-05 | -6.3372135E-06 | 4.1950882E-05 | 5.1165981E-05 | 0 |
| 11 | -1 | 4.447688E-03 | 7.0447659E-04 | -1.597585E-04 | -1.2226354E-04 | 2.0706981E-05 | 8.2841831E-05 | 0 |

| surface | A10 |
|---|---|
| 6 | -9.8547046E-06 |
| 7 | -1.4400348E-05 |
| 8 | 8.2552989E-06 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.66 | mm | 0.0186 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants,
  aspheric terms.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
