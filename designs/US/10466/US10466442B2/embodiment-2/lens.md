# Infrared lens, 4 elements, 3.2 mm, f/2.04

- lens: US10466442B2/embodiment-2
- source: US10466442B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.2
- f_number: 2.04
- half_field_deg: 11.3
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Lens system, projection device,
detecting module and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 3.2 mm at f/2.04, with a half field of 11.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 550 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.015 | air | stop |
| 2 | infinity | 0.18 | 1.451 / 67.8 |  |
| 3 | infinity | 0.015 | air |  |
| 4 | infinity | 0.18 | 1.508 / 64.2 |  |
| 5 | infinity | 0.08 | air |  |
| 6 | 1.099 | 0.907 | 1.508 / 64.2 | element 1, asphere |
| 7 | -2.508 | 0.357 | air | asphere |
| 8 | -20.353 | 0.25 | 1.641 / 19.5 | element 2, asphere |
| 9 | 0.742 | 0.6 | air | asphere |
| 10 | 1.425 | 0.33 | 1.641 / 19.5 | element 3, asphere |
| 11 | 1.08 | 0.374 | air | asphere |
| 12 | 0.936 | 0.4 | 1.626 / 21.5 | element 4, asphere |
| 13 | 27.778 | 0.135 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -0.62196 | 3.1623E-02 | 3.0799E-02 | 7.7548E-02 | -1.3407E-01 | 4.8283E-02 |
| 7 | -10.556 | 4.2819E-01 | -4.4288E-01 | 5.5955E-02 | -1.8201E-01 | 2.5453E-01 |
| 8 | 90 | 2.3144E+00 | -8.6225E+00 | 2.4494E+01 | -5.7401E+01 | 5.1358E+01 |
| 9 | 0.16668 | 2.7379E+00 | -6.7621E+00 | 4.2572E+01 | -2.2936E+02 | 3.2092E+02 |
| 10 | 0.06912 | -1.0794E+00 | 2.3106E+00 | -6.0639E+00 | 1.071E+01 | -7.7529E+00 |
| 11 | -2.5504 | -1.9899E+00 | 3.7354E+00 | -8.6617E+00 | 1.243E+01 | -7.4927E+00 |
| 12 | 0.181 | -3.3245E-01 | -6.8095E-01 | 4.0885E+00 | -1.6529E+01 | 1.7253E+01 |
| 13 | 90 | -2.7306E-02 | 3.1734E+00 | -1.2168E+01 | 1.5218E+01 | -5.0918E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.64 | mm | 0.0131 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.11 | mm | 0.00888 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.08 | mm | 0.0886 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.54 | mm | 0.0123 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
