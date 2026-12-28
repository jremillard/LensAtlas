# Camera lens, 5 elements, 5.66 mm, f/2.3

- lens: US10816759B2/example-3
- source: US10816759B2
- example: Example 3, TABLE-US-00006 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.66
- f_number: 2.3
- half_field_deg: 28.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD. from the patent "Imaging lens and
optical apparatus". It has 5 elements and 4 aspheric surfaces. The focal length is 5.66 mm at f/2.3,
with a half field of 28.3 degrees.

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
- Half field: 28.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.99 | 2.7595 | 1.651 / 56.24 | element 1 |
| 2 | 3.6532 | 4.1086 | air |  |
| 3 | 22.0301 | 4.3424 | 1.83481 / 42.72 | element 2 |
| 4 | -7.3388 | 1.0927 | air |  |
| 5 | infinity | 1.365 | air | stop |
| 6 | -3.7526 | 0.7501 | 1.63367 / 23.82 | element 3, asphere |
| 7 | 4.8091 | 0.4002 | air | asphere |
| 8 | 4.7339 | 2.1 | 1.53112 / 55.3 | element 4, asphere |
| 9 | -3.819 | 0.2 | air | asphere |
| 10 | 8.8446 | 2.2162 | 1.6993 / 51.11 | element 5 |
| 11 | 77.4201 | 4.9403 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | 1.8409878 | -9.1703722E-04 | -1.9376229E-02 | 9.0887541E-03 | 8.0889028E-03 | -4.3817221E-03 | -7.4314296E-04 | 4.6909964E-04 |
| 7 | -5.5088224 | -3.1850805E-02 | -7.2724912E-03 | 1.2629474E-02 | 7.9050198E-04 | -2.2165421E-03 | -1.6387262E-05 | 1.4078055E-04 |
| 8 | -5.8289277 | -1.6137484E-02 | 0 | 2.2691205E-03 | 0 | -1.4816108E-04 | 0 | 0 |
| 9 | -0.88505849 | 2.1437873E-04 | 0 | -3.3032942E-04 | 0 | 3.0806623E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.66 | mm | 0.0226 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 4.94 | mm | 0.0198 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
