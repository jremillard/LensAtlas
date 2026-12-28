# Infrared lens, 5 elements, 0.98 mm, f/1.43

- lens: US12429670B2/embodiment-1
- source: US12429670B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 0.98
- f_number: 1.43
- half_field_deg: 60.8
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, image capturing
unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 0.98 mm
at f/1.43, with a half field of 60.8 degrees.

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
- Half field: 60.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.5518 | 0.582 | 1.536 / 56.1 | element 1, asphere |
| 2 | 1.6875 | 0.782 | air | asphere |
| 3 | -43.29 | 0.543 | 1.634 / 20.4 | element 2, asphere |
| 4 | 42.5263 | 0.92 | air | asphere |
| 5 | infinity | -0.123 | air | stop |
| 6 | 2.7656 | 0.6 | 1.616 / 23.5 | element 3, asphere |
| 7 | -1.7162 | 0.163 | air | asphere |
| 8 | infinity | -0.03 | air |  |
| 9 | 3.9515 | 0.595 | 1.535 / 56 | element 4, asphere |
| 10 | -9.0387 | 0.496 | air | asphere |
| 11 | 4.0828 | 0.632 | 1.656 / 18.4 | element 5, asphere |
| 12 | 2.906 | 0.3 | air | asphere |
| 13 | infinity | 0.21 | 1.508 / 64.2 |  |
| 14 | infinity | 0.142 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 8.3593539E-02 | -4.0517384E-02 | 1.6444336E-02 | -4.7296987E-03 | 9.1729307E-04 | -1.1247694E-04 | 7.8112745E-06 |
| 2 | -0.224124 | -5.2674891E-02 | 4.4839812E-02 | -1.3656893E-01 | 1.6298222E-01 | -1.0407518E-01 | 3.7141405E-02 | -6.2741394E-03 |
| 3 | -90 | -1.6362508E-01 | 1.9742437E-01 | -2.4645234E-02 | -8.7120558E-02 | 7.5428747E-02 | -2.7468011E-02 | 3.6002913E-03 |
| 4 | 90 | 2.5001246E-02 | 8.5029816E-01 | -3.7271729E+00 | 1.4832224E+01 | -3.597892E+01 | 5.2335068E+01 | -4.0911897E+01 |
| 6 | 7.10145 | -7.080632E-03 | -5.0409436E-03 | 2.7721449E-01 | -7.310147E-01 | 1.1434521E+00 | -9.2252791E-01 | 3.1366779E-01 |
| 7 | 0.0643499 | 1.7641708E-01 | -3.0068958E-01 | 1.7410407E+00 | -6.0375063E+00 | 1.3030941E+01 | -1.4746394E+01 | 6.9581802E+00 |
| 9 | -2.08031 | 1.2485767E-01 | -1.1522419E-02 | -6.6218933E-01 | 3.3835078E+00 | -8.5269713E+00 | 1.1901496E+01 | -8.8791584E+00 |
| 10 | 71.7109 | -1.3983631E-01 | -1.2621514E-01 | 1.9055573E+00 | -8.1890036E+00 | 2.1940566E+01 | -3.7582002E+01 | 3.9576424E+01 |
| 11 | -21.3547 | -3.8751229E-01 | -8.1246782E-01 | 3.4895146E+00 | -1.1260737E+01 | 1.8529167E+01 | -1.0106702E+01 | -1.0744885E+01 |
| 12 | 3.07189 | -1.2658722E-01 | -2.4192167E-01 | 4.5365213E-01 | -3.8479703E-01 | 1.2145693E-01 | 9.3030311E-02 | -1.2108118E-01 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -2.3370966E-07 | 0 |
| 2 | 3.0459573E-04 | 0 |
| 3 | 0 | 0 |
| 4 | 1.2903331E+01 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 2.7625957E+00 | 0 |
| 10 | -2.3474553E+01 | 6.0384805E+00 |
| 11 | 1.7352937E+01 | -6.5500377E+00 |
| 12 | 5.1252503E-02 | -7.8231309E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.98 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.22 | mm | 0.0178 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -33.75 | mm | 0.27 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.81 | mm | 0.0145 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.22 | mm | 0.0418 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -19.52 | mm | 0.156 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
