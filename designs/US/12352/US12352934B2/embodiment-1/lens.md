# Infrared lens, 2 elements, 2.69 mm, f/2.24

- lens: US12352934B2/embodiment-1
- source: US12352934B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: infrared lens
- elements: 2
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 2.69
- f_number: 2.24
- half_field_deg: 10.5
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Projection lens system, projection
apparatus and electronic device". It has 2 elements and 4 aspheric surfaces. The focal length is
2.69 mm at f/2.24, with a half field of 10.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.01 | air | stop |
| 2 | 0.91581 | 1.22 | 1.641 / 19.5 | element 1, asphere |
| 3 | 1.12939 | 0.237 | air | asphere |
| 4 | -1.26436 | 1.36 | 1.641 / 19.5 | element 2, asphere |
| 5 | -0.85917 | 0.501 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 1.18857E-03 | -1.34037E-01 | 4.53462E-01 | -8.30254E-01 | 4.73254E-01 |
| 3 | 0 | 4.57079E-01 | -2.22219E+00 | 4.8487E+01 | -5.00503E+02 | 1.83178E+03 |
| 4 | 0 | -8.38123E-01 | -8.05146E+00 | 1.11214E+02 | -1.22438E+03 | 3.84208E+03 |
| 5 | 0 | 1.90638E-01 | -6.48769E-01 | 2.80347E+00 | -5.4193E+00 | 4.76439E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.69 | mm | 0.0108 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.34 | mm | 0.0187 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.81 | mm | 0.0145 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
