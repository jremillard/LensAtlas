# Wide-angle lens, 4 elements, 1.2 mm, f/2.04

- lens: US11125976B2/embodiment-2
- source: US11125976B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.2
- f_number: 2.04
- half_field_deg: 65.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system comprising
four lenses of −−+−, +−+−, +++− or −++− refractive powers, image capturing unit and electronic
device". It has 4 elements and 8 aspheric surfaces. The focal length is 1.2 mm at f/2.04, with a
half field of 65.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.248 | 0.192 | 1.545 / 56.1 | element 1, asphere |
| 2 | -1.28 | 0.173 | air | asphere |
| 3 | infinity | 0.078 | air | stop |
| 4 | -4.19 | 0.201 | 1.66 / 20.4 | element 2, asphere |
| 5 | -13.363 | 0.037 | air | asphere |
| 6 | 191.105 | 0.762 | 1.544 / 56 | element 3, asphere |
| 7 | -0.599 | 0.03 | air | asphere |
| 8 | 0.76 | 0.28 | 1.66 / 20.4 | element 4, asphere |
| 9 | 0.496 | 0.43 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.383 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -24.372 | 3.184E-01 | -5.1676E-01 | 3.7278E-01 | -7.6265E-02 | -1.0625E-02 | 0 | 0 |
| 2 | -83.778 | 2.2917E-01 | -5.0051E-01 | 2.6504E-01 | 3.653E-01 | -2.95E-01 | 0 | 0 |
| 4 | -99 | 6.1954E-01 | -3.0153E+01 | 2.4503E+02 | -9.1926E+02 | 0 | 0 | 0 |
| 5 | 25.938 | 1.6418E+00 | -1.7828E+01 | 6.7802E+01 | -1.2208E+02 | 0 | 0 | 0 |
| 6 | -99 | 2.8603E+00 | -2.2668E+01 | 9.7724E+01 | -2.3394E+02 | 2.9263E+02 | -1.4709E+02 | 0 |
| 7 | -1.9697 | -3.2141E-01 | -1.7967E+00 | 1.0888E+01 | -3.0289E+01 | 3.719E+01 | -1.0118E+01 | 0 |
| 8 | -2.9856 | -1.8614E-01 | -1.4373E+00 | 1.6568E+00 | 7.219E+00 | -2.8164E+01 | 3.46E+01 | -1.4218E+01 |
| 9 | -1.6406 | -1.0961E+00 | 1.6463E+00 | -2.0156E+00 | 1.5661E+00 | -7.0618E-01 | 1.515E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 80.22 | mm | 0.642 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.33 | mm | 0.0746 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.75 | mm | 0.03 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element1` (calculated 82.0385): weak meniscus (80.22), sensitive to rounding
  of radii (table 82.04).
