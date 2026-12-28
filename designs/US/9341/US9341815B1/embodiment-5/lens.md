# Infrared lens, 3 elements, 2.21 mm, f/2.4

- lens: US9341815B1/embodiment-5
- source: US9341815B1
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: infrared lens
- elements: 3
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.21
- f_number: 2.4
- half_field_deg: 30.2
- wavelength_um: 0.81
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length
is 2.21 mm at f/2.4, with a half field of 30.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.81 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.017 | 0.847 | 1.57 / 30.2 | element 1, asphere |
| 2 | -2.602 | -0.005 | air | asphere |
| 3 | infinity | 0.462 | air | stop |
| 4 | -0.71 | 0.303 | 1.57 / 30.2 | element 2, asphere |
| 5 | -0.508 | 0.035 | air | asphere |
| 6 | 2.147 | 0.3 | 1.57 / 30.2 | element 3, asphere |
| 7 | 0.664 | 0.5 | air | asphere |
| 8 | infinity | 0.21 | 1.511 / 64.2 |  |
| 9 | infinity | 0.395 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.1133 | -1.1629E-01 | -1.1942E-01 | 9.0142E-02 | -1.9929E-01 | 0 | 0 | 0 |
| 2 | -39.407 | -4.8972E-01 | 6.2739E-02 | 5.0065E+00 | -1.437E+01 | 0 | 0 | 0 |
| 4 | -2.6662 | -6.2132E-01 | -6.7032E-01 | -2.884E+01 | 4.0937E+02 | -1.3893E+03 | 1.503E+03 | 0 |
| 5 | -7.6139 | -5.8237E+00 | 4.7157E+01 | -2.6195E+02 | 8.7454E+02 | -1.4452E+03 | 9.1666E+02 | 0 |
| 6 | -21.61 | -3.0871E+00 | 1.9178E+01 | -8.8574E+01 | 2.6288E+02 | -4.6607E+02 | 4.425E+02 | -1.7194E+02 |
| 7 | -8.6592 | -1.02E+00 | 2.908E+00 | -6.7775E+00 | 9.8232E+00 | -8.1434E+00 | 3.1542E+00 | -3.4105E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.21 | mm | 0.00884 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.13 | mm | 0.017 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.02 | mm | 0.0162 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.82 | mm | 0.0146 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
