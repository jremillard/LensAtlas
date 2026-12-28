# Infrared lens, 4 elements, 3.25 mm, f/2.08

- lens: US10466442B2/embodiment-7
- source: US10466442B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.25
- f_number: 2.08
- half_field_deg: 10.5
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Lens system, projection device,
detecting module and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 3.25 mm at f/2.08, with a half field of 10.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 650 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.015 | air | stop |
| 2 | infinity | 0.2 | 1.451 / 67.8 |  |
| 3 | infinity | 0.015 | air |  |
| 4 | infinity | 0.2 | 1.508 / 64.2 |  |
| 5 | infinity | 0.08 | air |  |
| 6 | 1.135 | 0.8 | 1.553 / 37.4 | element 1, asphere |
| 7 | -1.001 | 0.104 | air | asphere |
| 8 | -0.933 | 0.544 | 1.641 / 19.5 | element 2, asphere |
| 9 | 1.297 | 0.133 | air | asphere |
| 10 | 0.459 | 0.25 | 1.641 / 19.5 | element 3, asphere |
| 11 | 0.395 | 0.76 | air | asphere |
| 12 | -5.908 | 0.509 | 1.604 / 36.3 | element 4, asphere |
| 13 | -0.981 | 0.08 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -0.16871 | -2.4569E-02 | -4.5758E-02 | 3.2996E-02 | -1.4079E-01 | 6.0571E-02 |
| 7 | -14.072 | 2.9729E-01 | -4.5765E-01 | 2.0886E-01 | 4.0805E-01 | -3.5707E-01 |
| 8 | -17.269 | 6.1961E-01 | -1.1603E+00 | 1.7995E+00 | -7.7663E-01 | 0 |
| 9 | 2.7212 | -1.4045E+00 | 4.9087E+00 | -1.3111E+01 | 1.9773E+01 | 0 |
| 10 | -3.2748 | 2.3407E-01 | -1.2495E+01 | 4.2121E+01 | -5.0937E+01 | 0 |
| 11 | -0.50369 | -1.9303E+00 | -1.1503E+01 | 6.5806E+01 | -1.4202E+02 | 0 |
| 12 | -0.45421 | 1.2182E-01 | -1.2631E-01 | 1.7378E+00 | -9.07E-01 | -2.2676E-01 |
| 13 | -2.2334 | -2.3588E-01 | -1.0495E-01 | 1.216E+00 | -3.0406E+00 | 5.0434E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.25 | mm | 0.013 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.11 | mm | 0.00888 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -0.77 | mm | 0.00616 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.37 | mm | 0.067 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.87 | mm | 0.015 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
