# Infrared lens, 4 elements, 2.35 mm, f/1.13

- lens: US10908391B2/embodiment-9
- source: US10908391B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 2.35
- f_number: 1.13
- half_field_deg: 40
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 2.35 mm at f/1.13, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.688 | 0.549 | 1.617 / 23.5 | element 1, asphere |
| 2 | 3.244 | 0.126 | air | asphere |
| 3 | infinity | 0.3 | air | stop |
| 4 | 5.657 | 0.403 | 1.617 / 23.5 | element 2, asphere |
| 5 | 11.049 | 0.251 | air | asphere |
| 6 | -1.861 | 0.521 | 1.617 / 23.5 | element 3, asphere |
| 7 | -1.13 | 0.03 | air | asphere |
| 8 | 1.152 | 0.398 | 1.634 / 20.4 | element 4, asphere |
| 9 | 0.948 | 0.6 | air | asphere |
| 10 | infinity | 0.21 | 1.508 / 64.2 |  |
| 11 | infinity | 0.384 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -13.734 | 2.9002E-01 | -3.6358E-01 | 3.9483E-01 | -3.058E-01 | 1.4923E-01 | -3.8456E-02 | 0 |
| 2 | -89.657 | 2.4773E-01 | -6.2436E-01 | 1.0104E+00 | -1.0381E+00 | 5.3402E-01 | -1.079E-01 | 0 |
| 4 | 8.3485 | -8.3998E-02 | -1.231E-01 | -2.4484E-01 | 5.7322E-01 | -6.6121E-01 | 2.7122E-01 | 0 |
| 5 | 75.718 | 7.1788E-02 | -2.9357E-01 | 2.6791E-01 | -1.2575E-01 | -2.5169E-01 | 2.8788E-01 | -8.117E-02 |
| 6 | -1.5061 | 3.9047E-01 | -7.5768E-01 | 8.4409E-01 | -1.4242E-01 | -7.6366E-01 | 7.1453E-01 | -1.9294E-01 |
| 7 | -2.2318 | 7.1618E-02 | -5.5409E-01 | 1.2616E+00 | -1.6599E+00 | 1.2907E+00 | -5.2636E-01 | 8.7082E-02 |
| 8 | -0.87602 | -3.1363E-01 | 1.0677E-01 | -1.6117E-02 | -3.5388E-03 | 9.743E-05 | 8.0087E-04 | -1.4584E-04 |
| 9 | -1.1328 | -3.7316E-01 | 2.5056E-01 | -1.406E-01 | 5.6171E-02 | -1.4672E-02 | 2.1287E-03 | -1.2382E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.35 | mm | 0.0094 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.02 | mm | 0.0402 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 18.26 | mm | 0.146 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.67 | mm | 0.0294 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -35.02 | mm | 0.28 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
