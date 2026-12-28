# Infrared lens, 5 elements, 3.37 mm, f/2.27

- lens: US10466442B2/embodiment-3
- source: US10466442B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.37
- f_number: 2.27
- half_field_deg: 10.1
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Lens system, projection device,
detecting module and electronic device". It has 5 elements and 8 aspheric surfaces. The focal length
is 3.37 mm at f/2.27, with a half field of 10.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 750 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.019 | air | stop |
| 2 | infinity | 0.325 | 1.451 / 67.8 |  |
| 3 | infinity | 0.019 | air |  |
| 4 | infinity | 0.413 | 1.508 / 64.2 |  |
| 5 | infinity | 0.1 | air |  |
| 6 | 1.203 | 0.683 | 1.616 / 23.3 | element 1, asphere |
| 7 | 6.908 | 0.063 | air | asphere |
| 8 | 1.772 | 0.313 | 1.634 / 20.4 | element 2, asphere |
| 9 | 0.233 | 0.013 | 1.477 / 53.2 | element 3, asphere |
| 10 | 0.252 | 0.568 | 1.616 / 23.3 | element 4, asphere |
| 11 | 0.74 | 0.556 | air | asphere |
| 12 | -2.1 | 0.921 | 1.535 / 56 | element 5, asphere |
| 13 | -0.86 | 0.25 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.42773 | 3.3649E-02 | 2.2413E-04 | 3.3367E-02 | -2.6452E-02 |
| 7 | 10.516 | 2.2401E-01 | -1.5734E-01 | -3.5707E-01 | 2.6328E-01 |
| 8 | -25.06 | 4.4862E-01 | -3.5696E-01 | -4.2475E-01 | 2.1585E-01 |
| 9 | -1.3012 | 2.0387E+00 | 1.7235E+00 | -2.695E+01 | 0 |
| 10 | -1.187 | 2.2397E+00 | 5.6946E-01 | -2.6834E+01 | 0 |
| 11 | 0.65143 | 4.5217E-01 | 2.1604E+00 | -1.1941E+01 | 5.2836E+01 |
| 12 | 8.1623 | -1.6541E-01 | -3.6663E-01 | 9.1205E-01 | -6.6772E+00 |
| 13 | -0.52525 | -1.0704E-01 | -1.3288E-01 | 9.8926E-02 | -4.5545E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.37 | mm | 0.0135 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.26 | mm | 0.0181 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -0.46 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 0.43 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.16 | mm | 0.0173 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
