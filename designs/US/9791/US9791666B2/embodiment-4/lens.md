# Infrared lens, 4 elements, 4.99 mm, f/2.27

- lens: US9791666B2/embodiment-4
- source: US9791666B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.99
- f_number: 2.27
- half_field_deg: 14.3
- wavelength_um: 0.83
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 4.99 mm at f/2.27, with a half field of 14.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.83 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.419 | 0.86 | 1.528 / 55.7 | element 1, asphere |
| 2 | -9.12 | -0.086 | air | asphere |
| 3 | infinity | 0.162 | air | stop |
| 4 | 11.952 | 0.232 | 1.621 / 23.5 | element 2, asphere |
| 5 | 2.093 | 1.626 | air | asphere |
| 6 | -3.567 | 0.25 | 1.621 / 23.5 | element 3, asphere |
| 7 | -2.378 | 0.08 | air | asphere |
| 8 | -1.3 | 0.28 | 1.537 / 55.9 | element 4, asphere |
| 9 | -3.861 | 0.3 | air | asphere |
| 10 | infinity | 0.3 | 1.51 / 64.2 |  |
| 11 | infinity | 0.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.4721 | 1.779E-01 | -1.7115E-01 | 2.0481E-01 | -2.0709E-01 | 1.0085E-01 | -2.3594E-02 |
| 2 | 8.485 | -3.1581E-02 | 2.7897E-01 | -6.1422E-01 | 5.1376E-01 | -1.8667E-01 | 1.99E-02 |
| 4 | 48.894 | 9.0735E-02 | 1.945E-01 | 1.1442E-01 | -1.2658E+00 | 1.7023E+00 | -6.8302E-01 |
| 5 | 1.0795 | 2.0031E-01 | -5.3754E-01 | 3.7872E+00 | -1.0451E+01 | 1.353E+01 | -6.4325E+00 |
| 6 | -3.1159 | -1.9238E-01 | -1.1593E-01 | -1.3999E+00 | 3.9815E+00 | -5.7848E+00 | 3.2345E+00 |
| 7 | -0.18026 | 4.4412E-01 | -6.9561E-01 | -1.1681E+00 | 2.771E+00 | -2.2943E+00 | 8.0194E-01 |
| 8 | -0.35734 | 9.3218E-01 | -1.444E+00 | 7.2257E-01 | -2.06E-02 | 1.0073E-01 | -7.9213E-02 |
| 9 | -1.0419 | 1.846E-01 | -5.8474E-01 | 8.5458E-01 | -6.4057E-01 | 1.9913E-01 | -6.3669E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.99 | mm | 0.02 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.39 | mm | 0.0191 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.13 | mm | 0.033 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.64 | mm | 0.0851 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.8 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
