# Infrared lens, 6 elements, 1.55 mm, f/1.47

- lens: US10509202B2/embodiment-1
- source: US10509202B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: infrared lens
- elements: 6
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.55
- f_number: 1.47
- half_field_deg: 68
- wavelength_um: 0.865
- reading: program

## Description

An infrared lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 6 elements and 10 aspheric surfaces. The focal length
is 1.55 mm at f/1.47, with a half field of 68 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.865 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.183 | 1.327 | 1.771 / 43.9 | element 1 |
| 2 | 3.451 | 1.637 | air |  |
| 3 | 22.525 | 0.493 | 1.536 / 55.9 | element 2, asphere |
| 4 | 1.96 | 0.845 | air | asphere |
| 5 | 2.705 | 0.46 | 1.637 / 20.4 | element 3, asphere |
| 6 | 20.544 | 1.428 | air | asphere |
| 7 | -1.49 | 0.582 | 1.536 / 55.9 | element 4, asphere |
| 8 | -2.169 | -0.135 | air | asphere |
| 9 | infinity | 0.204 | air | stop |
| 10 | 2.754 | 1.429 | 1.619 / 23.5 | element 5, asphere |
| 11 | -3.34 | 1.566 | air | asphere |
| 12 | 8.398 | 1.493 | 1.619 / 23.3 | element 6, asphere |
| 13 | 5.824 | 0.3 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.311 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -4.1181 | -4.0784E-02 | 2.5304E-02 | -7.2106E-03 | 1.2653E-03 | -1.2484E-04 | 5.0246E-06 | 0 |
| 4 | -3.1324 | -6.2406E-02 | 3.2654E-02 | -1.005E-02 | 2.8497E-03 | -5.6898E-04 | 4.5851E-05 | 0 |
| 5 | -4.519 | -1.8082E-02 | -3.1486E-02 | 8.2836E-03 | 1.1642E-03 | -4.7918E-04 | 3.3148E-05 | 0 |
| 6 | 55.834 | -1.1427E-02 | -1.778E-02 | 4.6538E-03 | 8.1991E-04 | -1.9275E-04 | 0 | 0 |
| 7 | -0.49576 | 1.2222E-01 | -9.8368E-02 | 7.0601E-02 | -3.6301E-02 | 1.1079E-02 | -1.3195E-03 | 0 |
| 8 | -2.5796 | -6.3781E-03 | -1.638E-02 | 1.4153E-02 | -5.6254E-03 | 1.1038E-03 | 3.7314E-05 | 0 |
| 10 | -3.0039 | -4.4136E-02 | 2.1524E-02 | -9.7066E-03 | 3.2697E-03 | -4.8148E-04 | 2.703E-05 | 0 |
| 11 | -0.77049 | -1.6306E-02 | 5.3716E-03 | -4.8532E-03 | 3.1046E-03 | -9.1307E-04 | 1.1444E-04 | 0 |
| 12 | 7.0839 | -5.3749E-02 | 2.5257E-02 | -1.6539E-02 | 3.4772E-03 | 1.8494E-03 | -9.7772E-04 | 1.2038E-04 |
| 13 | 1.6052 | -7.6762E-02 | 3.6102E-02 | -1.6682E-02 | 2.4954E-03 | 8.5346E-04 | -3.5115E-04 | 3.4033E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.55 | mm | 0.0062 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.85 | mm | 0.0468 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.04 | mm | 0.0323 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.84 | mm | 0.0387 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.68 | mm | 0.101 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.68 | mm | 0.0214 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -39.47 | mm | 0.316 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
