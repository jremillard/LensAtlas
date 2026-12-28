# Infrared lens, 6 elements, 3.19 mm, f/1.75

- lens: US12800881B2/embodiment-6
- source: US12800881B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: infrared lens
- elements: 6
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.19
- f_number: 1.75
- half_field_deg: 58
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system
comprising six lenses, image capturing unit and electronic device". It has 6 elements and 12
aspheric surfaces. The focal length is 3.19 mm at f/1.75, with a half field of 58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.0837 | 1.093 | 1.551 / 44.6 | element 1, asphere |
| 2 | 110.3607 | 2.377 | air | asphere |
| 3 | infinity | 0.162 | air | stop |
| 4 | -45.4545 | 0.882 | 1.526 / 56 | element 2, asphere |
| 5 | -4.4205 | 0.05 | air | asphere |
| 6 | -8.6495 | 0.4 | 1.664 / 16.3 | element 3, asphere |
| 7 | 33.3041 | 0.221 | air | asphere |
| 8 | 8.7836 | 3.2 | 1.553 / 37.4 | element 4, asphere |
| 9 | -24.3902 | 0.102 | air | asphere |
| 10 | 14.6007 | 1.522 | 1.526 / 56 | element 5, asphere |
| 11 | -2.626 | -1.768 | air | asphere |
| 12 | infinity | 1.818 | air |  |
| 13 | 2.2687 | 0.87 | 1.664 / 16.3 | element 6, asphere |
| 14 | 1.4344 | 2.553 | air | asphere |
| 15 | infinity | 0.4 | 1.508 / 64.2 |  |
| 16 | infinity | 0.316 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.32351 | 2.54854E-02 | -3.52137E-03 | 4.43371E-04 | -3.9252E-05 | 2.2724E-06 | -7.59769E-08 | 1.11755E-09 |
| 2 | -90 | 2.74265E-02 | -1.81935E-03 | -5.3375E-05 | 7.29974E-05 | -7.85699E-06 | 2.17878E-07 | 0 |
| 4 | 90 | -4.69128E-03 | -3.50705E-03 | 1.32719E-03 | -1.18887E-03 | 0 | 0 | 0 |
| 5 | 2.04842 | -4.68351E-02 | 1.8752E-02 | -6.48429E-03 | 2.7489E-04 | 4.67815E-05 | 0 | 0 |
| 6 | 0.0255537 | -5.73406E-02 | 1.81247E-02 | -2.60612E-03 | -1.01747E-03 | 3.10937E-04 | 0 | 0 |
| 7 | 74.6499 | -3.47286E-02 | 1.08814E-02 | -1.12424E-03 | -2.65958E-05 | 8.27487E-06 | 0 | 0 |
| 8 | 3.63058 | -2.33502E-02 | 5.94936E-03 | -7.04417E-04 | 4.34198E-05 | -1.16297E-06 | 0 | 0 |
| 9 | -90 | -9.41776E-02 | 3.54103E-02 | -8.47747E-03 | 1.29533E-03 | -1.24367E-04 | 6.82406E-06 | -1.60225E-07 |
| 10 | 8.80339 | -8.54432E-02 | 3.33862E-02 | -7.5963E-03 | 1.08114E-03 | -9.6494E-05 | 4.85147E-06 | -1.02563E-07 |
| 11 | -0.524353 | 3.14457E-02 | -8.57175E-03 | 2.00804E-03 | -2.96246E-04 | 2.58481E-05 | -1.24544E-06 | 2.61914E-08 |
| 13 | -1.72573 | -4.82213E-03 | -6.61026E-04 | 2.80072E-05 | 9.97294E-06 | -2.71692E-06 | 2.5563E-07 | -8.1931E-09 |
| 14 | -2.85842 | 1.01592E-02 | -3.6817E-03 | 5.4434E-04 | -5.39541E-05 | 3.45832E-06 | -1.2865E-07 | 2.04514E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.19 | mm | 0.0128 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.8 | mm | 0.0704 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.25 | mm | 0.074 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.3 | mm | 0.0824 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.09 | mm | 0.0967 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.37 | mm | 0.035 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -10.06 | mm | 0.0805 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
