# Infrared lens, 5 elements, 1 mm, f/1.41

- lens: US12429670B2/embodiment-3
- source: US12429670B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.41
- half_field_deg: 62.2
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, image capturing
unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 1 mm at
f/1.41, with a half field of 62.2 degrees.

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
- Half field: 62.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.4431 | 0.55 | 1.536 / 56.1 | element 1, asphere |
| 2 | 1.6426 | 0.769 | air | asphere |
| 3 | 9.0914 | 0.55 | 1.634 / 20.4 | element 2, asphere |
| 4 | 6.2078 | 0.913 | air | asphere |
| 5 | infinity | -0.115 | air | stop |
| 6 | 2.7331 | 0.734 | 1.616 / 23.5 | element 3, asphere |
| 7 | -1.4712 | 0.081 | air | asphere |
| 8 | infinity | -0.021 | air |  |
| 9 | 4.7281 | 0.473 | 1.535 / 56 | element 4, asphere |
| 10 | 7.8706 | 0.59 | air | asphere |
| 11 | 2.1649 | 0.45 | 1.634 / 20.4 | element 5, asphere |
| 12 | 2.8211 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.508 / 64.2 |  |
| 14 | infinity | 0.162 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 8.3593539E-02 | -4.0517384E-02 | 1.6444336E-02 | -4.7296987E-03 | 9.1729307E-04 | -1.1247694E-04 | 7.8112745E-06 |
| 2 | -0.224124 | -5.2674891E-02 | 4.4839812E-02 | -1.3656893E-01 | 1.6298222E-01 | -1.0407518E-01 | 3.7141405E-02 | -6.2741394E-03 |
| 3 | 0.134785 | -1.4887011E-01 | 1.5024695E-01 | -3.4500481E-02 | 1.0037386E-03 | -1.1882071E-02 | 9.6405471E-03 | -2.4963043E-03 |
| 4 | 0.052827 | -1.631594E-02 | 1.3588904E+00 | -6.6727521E+00 | 2.4693608E+01 | -5.5622492E+01 | 7.5720463E+01 | -5.6002019E+01 |
| 6 | 5.71514 | -2.9149103E-02 | 2.5363593E-02 | -4.3558977E-02 | -4.3906125E-02 | 5.2355767E-01 | -8.7591359E-01 | 4.4913588E-01 |
| 7 | 0.319298 | 8.9574316E-02 | 2.6446136E-01 | -7.296792E-01 | 1.2323895E+00 | -9.083283E-01 | 1.0706813E-01 | 1.6782099E-01 |
| 9 | -0.0291036 | -1.0746384E-01 | 8.1805327E-01 | -2.7609898E+00 | 7.1578846E+00 | -1.2026588E+01 | 1.243724E+01 | -7.1870638E+00 |
| 10 | -0.142218 | -3.3081376E-01 | 9.4991947E-01 | -4.8622589E+00 | 2.2868639E+01 | -6.6916108E+01 | 1.2097708E+02 | -1.3121343E+02 |
| 11 | 0.00288996 | -4.3173241E-01 | 2.296009E-01 | -3.089824E+00 | 1.3533372E+01 | -3.5289065E+01 | 5.5848332E+01 | -5.1232142E+01 |
| 12 | 0.00154026 | -9.5750029E-02 | -3.9396592E-01 | 7.0300288E-01 | -7.5529046E-01 | 5.2421176E-01 | -1.4247759E-01 | -7.1187014E-02 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -2.3370966E-07 | 0 |
| 2 | 3.0459573E-04 | 0 |
| 3 | 0 | 0 |
| 4 | 1.6873569E+01 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 1.7757856E+00 | 0 |
| 10 | 7.8214316E+01 | -1.9643709E+01 |
| 11 | 2.4804689E+01 | -4.8338835E+00 |
| 12 | 5.9144979E-02 | -1.1236891E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.17 | mm | 0.0174 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -33.33 | mm | 0.267 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.66 | mm | 0.0133 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 21.02 | mm | 0.168 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 11.59 | mm | 0.0927 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
