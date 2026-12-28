# Infrared lens, 4 elements, 3.76 mm, f/1.08

- lens: US11079570B2/embodiment-5
- source: US11079570B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.76
- f_number: 1.08
- half_field_deg: 22
- wavelength_um: 1.33
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly
and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length is 3.76 mm at
f/1.08, with a half field of 22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 1.33 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.448 | air | stop |
| 2 | 1.316 | 0.397 | 1.633 / 19.4 | element 1, asphere |
| 3 | 0.892 | 0.221 | air | asphere |
| 4 | 1.376 | 1.275 | 1.61 / 23.5 | element 2, asphere |
| 5 | -32.499 | 0.34 | air | asphere |
| 6 | infinity | 0.571 | air |  |
| 7 | -0.905 | 0.293 | 1.633 / 19.4 | element 3, asphere |
| 8 | -0.785 | 0.03 | air | asphere |
| 9 | 1.593 | 0.29 | 1.633 / 19.4 | element 4, asphere |
| 10 | 0.948 | 0.7 | air | asphere |
| 11 | infinity | 0.21 | 1.504 / 64.2 |  |
| 12 | infinity | 0.574 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.5898 | 7.7974E-02 | -6.6345E-02 | 3.3119E-02 | -1.1866E-02 | 1.8411E-03 | -7.3613E-05 | 0 |
| 3 | -1.8046 | -1.6232E-01 | 1.8106E-01 | -1.2677E-01 | 4.1293E-02 | -6.3806E-03 | 3.8773E-04 | 0 |
| 4 | -0.57827 | -1.2399E-01 | 7.0585E-02 | -3.288E-02 | 3.5068E-03 | 9.8603E-04 | -1.9163E-04 | 0 |
| 5 | -19.598 | -1.4321E-02 | -1.3615E-02 | 1.8875E-02 | -1.1007E-02 | 2.7903E-03 | -2.5454E-04 | 0 |
| 7 | -3.0967 | 3.2639E-02 | -2.1804E-01 | 3.5028E-01 | -2.4311E-01 | 9.073E-02 | -1.7511E-02 | 1.3825E-03 |
| 8 | -3.6881 | 1.6721E-01 | -7.3915E-01 | 1.3392E+00 | -1.318E+00 | 7.7399E-01 | -2.5206E-01 | 3.5265E-02 |
| 9 | -13.341 | 4.2124E-01 | -1.2702E+00 | 2.0372E+00 | -2.1823E+00 | 1.4395E+00 | -5.2612E-01 | 8.0361E-02 |
| 10 | -17.821 | 4.4921E-01 | -1.2129E+00 | 1.6898E+00 | -1.5088E+00 | 8.2003E-01 | -2.464E-01 | 3.1214E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.76 | mm | 0.015 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.86 | mm | 0.0549 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.2 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.8 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.48 | mm | 0.0358 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
