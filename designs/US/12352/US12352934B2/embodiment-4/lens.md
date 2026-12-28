# Infrared lens, 2 elements, 3.14 mm, f/2.62

- lens: US12352934B2/embodiment-4
- source: US12352934B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: infrared lens
- elements: 2
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.14
- f_number: 2.62
- half_field_deg: 9
- wavelength_um: 0.85
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Projection lens system, projection
apparatus and electronic device". It has 2 elements and 4 aspheric surfaces. The focal length is
3.14 mm at f/2.62, with a half field of 9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.85 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 4000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.035 | air | stop |
| 2 | 0.91112 | 1.103 | 1.683 / 53.2 | element 1, asphere |
| 3 | 1.10917 | 0.382 | air | asphere |
| 4 | -0.94479 | 1.466 | 1.673 / 14 | element 2, asphere |
| 5 | -0.92897 | 0.548 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -8.24236E-03 | -6.53451E-02 | 2.64338E-01 | -7.07505E-01 | 5.9718E-01 |
| 3 | 0 | 3.96302E-01 | -2.45275E+00 | 4.90078E+01 | -3.56605E+02 | 1.00284E+03 |
| 4 | 0 | -7.8246E-01 | -7.73276E+00 | 9.36103E+01 | -8.8854E+02 | 2.4404E+03 |
| 5 | 0 | 1.21236E-01 | -2.61321E-01 | 1.30873E+00 | -2.53919E+00 | 2.12984E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.14 | mm | 0.0126 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.29 | mm | 0.0183 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.15 | mm | 0.0172 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
