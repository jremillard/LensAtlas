# Infrared lens, 4 elements, 2.19 mm, f/2

- lens: US12271053B2/embodiment-4
- source: US12271053B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.19
- f_number: 2
- half_field_deg: 75.6
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical system,
image capturing unit and electronic device". It has 4 elements and 4 aspheric surfaces. The focal
length is 2.19 mm at f/2, with a half field of 75.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.548 | 0.58 | 1.787 / 46.6 | element 1 |
| 2 | 2.0095 | 2.715 | air |  |
| 3 | 2.9988 | 1.389 | 1.787 / 46.6 | element 2 |
| 4 | -7.175 | -0.034 | air |  |
| 5 | infinity | 0.774 | air | stop |
| 6 | -2.4986 | 1.083 | 1.656 / 18.4 | element 3, asphere |
| 7 | -1.9647 | 0.05 | air | asphere |
| 8 | 15.514 | 0.514 | 1.535 / 56 | element 4, asphere |
| 9 | 10.3144 | 2 | air | asphere |
| 10 | infinity | 0.7 | 1.508 / 64.2 |  |
| 11 | infinity | 0.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | -2.8265 | -4.76500775E-02 | 2.89228485E-02 | -4.74914944E-02 | 5.4187808E-02 | -2.85891566E-02 | 5.84091909E-03 |
| 7 | -4.81173 | -2.85903658E-02 | 1.11722607E-02 | -4.37850263E-03 | 2.37862885E-03 | 2.29063333E-05 | -1.03536113E-04 |
| 8 | 22.6876 | 1.55189214E-02 | -9.51119064E-03 | 1.3797488E-03 | 1.02257057E-03 | -2.97627636E-04 | 2.26626673E-05 |
| 9 | 10.3939 | -3.10408895E-02 | 1.60635285E-02 | -6.65267645E-03 | 1.72322067E-03 | -1.46855161E-04 | -7.2236936E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.19 | mm | 0.00876 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.93 | mm | 0.0234 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.86 | mm | 0.0229 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.77 | mm | 0.0622 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -59.55 | mm | 0.476 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
