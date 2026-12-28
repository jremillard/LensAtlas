# Infrared lens, 3 elements, 1.11 mm, f/1.43

- lens: US12541079B2/embodiment-1
- source: US12541079B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: infrared lens
- elements: 3
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.11
- f_number: 1.43
- half_field_deg: 30
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length
is 1.11 mm at f/1.43, with a half field of 30 degrees.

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
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.056 | air | stop |
| 2 | 0.7975 | 0.311 | 1.634 / 20.4 | element 1, asphere |
| 3 | 103.5225 | 0.094 | air | asphere |
| 4 | infinity | 0.234 | air |  |
| 5 | -0.2495 | 0.16 | 1.634 / 20.4 | element 2, asphere |
| 6 | -0.1451 | 0.031 | air | asphere |
| 7 | -0.2816 | 0.394 | 1.616 / 23.5 | element 3, asphere |
| 8 | -10.2137 | 0.09 | air | asphere |
| 9 | infinity | 0.15 | 1.508 / 64.2 |  |
| 10 | infinity | 0.226 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.27632 | -3.4143799E-02 | 3.1877358E+00 | -1.1170837E+02 | 1.1354586E+03 | -6.1913631E+03 | 1.2050764E+04 | 0 |
| 3 | 0 | -5.4555502E-01 | -2.2268547E+01 | 4.5600249E+02 | -6.1688774E+03 | 4.5018103E+04 | -1.6726253E+05 | 2.4954892E+05 |
| 5 | -1.08216 | -1.8386827E+01 | 7.8528843E+02 | -1.6355629E+04 | 2.2873742E+05 | -2.1144982E+06 | 1.2637684E+07 | -4.6889255E+07 |
| 6 | -3.59603 | -2.0437147E+01 | 5.6783908E+02 | -1.0153746E+04 | 1.3004677E+05 | -1.1329188E+06 | 6.6200745E+06 | -2.5042119E+07 |
| 7 | -16.9047 | 3.3291869E+01 | -1.0403513E+03 | 2.4715061E+04 | -4.4360356E+05 | 5.8606329E+06 | -5.6603299E+07 | 4.0004043E+08 |
| 8 | 0 | 5.2566232E-01 | -1.4349075E+01 | -1.5612009E+02 | 9.2605791E+03 | -1.609793E+05 | 1.6124264E+06 | -1.0624055E+07 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 9.8189215E+07 | -8.8678313E+07 | 0 | 0 | 0 | 0 | 0 |
| 6 | 5.5622213E+07 | -5.501618E+07 | 0 | 0 | 0 | 0 | 0 |
| 7 | -2.0692474E+09 | 7.7925169E+09 | -2.1059928E+10 | 3.969019E+10 | -4.9423273E+10 | 3.6483741E+10 | -1.2073867E+10 |
| 8 | 4.8419828E+07 | -1.5550192E+08 | 3.5129371E+08 | -5.4630021E+08 | 5.5633573E+08 | -3.3361278E+08 | 8.9182656E+07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.11 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.27 | mm | 0.0102 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.34 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -0.48 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
