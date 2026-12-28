# Infrared lens, 4 elements, 1.85 mm, f/1.1

- lens: US10908391B2/embodiment-6
- source: US10908391B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 1.85
- f_number: 1.1
- half_field_deg: 39
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 1.85 mm at f/1.1, with a half field of 39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.283 | 0.388 | 1.617 / 23.5 | element 1, asphere |
| 2 | 1.617 | 0.116 | air | asphere |
| 3 | infinity | 0.158 | air | stop |
| 4 | 1.482 | 0.304 | 1.617 / 23.5 | element 2, asphere |
| 5 | 2.542 | 0.213 | air | asphere |
| 6 | -2.428 | 0.534 | 1.617 / 23.5 | element 3, asphere |
| 7 | -1.02 | 0.03 | air | asphere |
| 8 | 0.974 | 0.28 | 1.617 / 23.5 | element 4, asphere |
| 9 | 0.753 | 0.5 | air | asphere |
| 10 | infinity | 0.21 | 1.508 / 64.2 |  |
| 11 | infinity | 0.251 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.1584 | -2.4317E-02 | 3.769E-01 | -1.3749E+00 | 2.5124E+00 | -2.3788E+00 | 8.2474E-01 | 0 |
| 2 | 0.12453 | -3.5094E-01 | 1.0381E+00 | -4.1289E+00 | 8.1186E+00 | -8.4296E+00 | 3.5727E+00 | 0 |
| 4 | 1.4778 | -5.8204E-02 | -1.6718E+00 | 5.1637E+00 | -1.5266E+01 | 1.949E+01 | -8.721E+00 | 0 |
| 5 | -14.548 | 5.5701E-01 | -1.8841E+00 | 3.8611E+00 | -7.2325E+00 | 6.7692E+00 | -2.3319E+00 | 0 |
| 6 | -84.543 | -1.3733E-02 | -2.5444E-02 | 2.102E+00 | -3.5387E+00 | 7.692E-02 | 3.4222E+00 | -1.9158E+00 |
| 7 | -1.4861 | -2.6832E-01 | 1.6194E+00 | -4.274E+00 | 5.3461E+00 | -6.7378E-01 | -3.0872E+00 | 1.5248E+00 |
| 8 | -2.1798 | -1.0464E+00 | 3.1031E+00 | -7.6438E+00 | 1.1599E+01 | -1.0114E+01 | 4.5939E+00 | -8.3426E-01 |
| 9 | -2.86 | -5.2267E-01 | 9.3634E-01 | -1.4893E+00 | 1.5479E+00 | -9.5306E-01 | 3.0494E-01 | -3.841E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.85 | mm | 0.0074 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.97 | mm | 0.0558 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.19 | mm | 0.0415 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.49 | mm | 0.0199 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.46 | mm | 0.0837 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
