# Infrared lens, 5 elements, 2.62 mm, f/2.1

- lens: US10338355B2/embodiment-4
- source: US10338355B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.62
- f_number: 2.1
- half_field_deg: 40.3
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Lens assembly". It has 5 elements
and 10 aspheric surfaces. The focal length is 2.62 mm at f/2.1, with a half field of 40.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.059 | air | stop |
| 2 | 2.145 | 0.35 | 1.566 / 30.2 | element 1, asphere |
| 3 | 2.488 | 0.052 | air | asphere |
| 4 | 1.602 | 0.54 | 1.535 / 55.9 | element 2, asphere |
| 5 | -4.082 | 0.05 | air | asphere |
| 6 | -2.073 | 0.25 | 1.634 / 20.4 | element 3, asphere |
| 7 | -16.648 | 0.301 | air | asphere |
| 8 | -2.844 | 0.656 | 1.634 / 20.4 | element 4, asphere |
| 9 | -0.517 | 0.05 | air | asphere |
| 10 | -4.084 | 0.35 | 1.634 / 20.4 | element 5, asphere |
| 11 | 0.649 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.508 / 64.2 |  |
| 13 | infinity | 0.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.9414 | -8.5151E-02 | 1.4136E-01 | -1.1954E+00 | 2.4707E+00 | -2.8733E+00 |
| 3 | -9.3083 | -5.7236E-01 | 1.7374E-01 | -9.5315E-01 | 1.6184E+00 | -5.3888E-01 |
| 4 | -9.8877 | -2.8569E-01 | -1.5508E-01 | -1.4912E+00 | 2.9476E+00 | -1.032E+00 |
| 5 | -49.666 | -3.5211E-01 | -8.6494E-02 | -1.4312E-01 | -3.7743E-01 | 5.6513E-01 |
| 6 | 2.4288 | -2.1979E-01 | 3.6141E-01 | 3.5162E-01 | -2.1277E+00 | 1.6155E+00 |
| 7 | 10 | -2.0408E-02 | 2.1386E-01 | -1.4433E-01 | -2.5172E-01 | 1.3961E-01 |
| 8 | 5.5234 | -2.2133E-01 | 1.0267E+00 | -2.6766E+00 | 2.8226E+00 | -9.8858E-01 |
| 9 | -4.4636 | -5.8476E-01 | 1.6874E+00 | -2.8432E+00 | 2.1029E+00 | -5.0741E-01 |
| 10 | 5.7857 | 2.6343E-01 | -2.8908E-01 | -2.4869E-01 | 4.1155E-01 | -1.4309E-01 |
| 11 | -9.2412 | -3.3472E-02 | -6.226E-02 | 3.1237E-02 | -5.1285E-03 | -1.0295E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.62 | mm | 0.0105 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 20.05 | mm | 0.16 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.23 | mm | 0.0178 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.76 | mm | 0.0301 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 0.9 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -0.86 | mm | 0.00688 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
