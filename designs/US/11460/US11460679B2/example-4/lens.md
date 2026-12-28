# Wide-angle lens, 5 elements, 1.1 mm, f/2

- lens: US11460679B2/example-4
- source: US11460679B2
- example: Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.1
- f_number: 2
- half_field_deg: 103.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 5
elements and 6 aspheric surfaces. The focal length is 1.1 mm at f/2, with a half field of 103.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 103.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.9939 | 1.7093 | 1.773 / 49.61 | element 1 |
| 2 | 2.3146 | 2.4459 | air |  |
| 3 | 28 | 0.7 | 1.535 / 56.11 | element 2, asphere |
| 4 | 1.4639 | 0.6923 | air | asphere |
| 5 | 10 | 1.2251 | 1.921 / 23.95 | element 3 |
| 6 | -5.4746 | 0.9526 | air |  |
| 7 | infinity | 0.5534 | air | stop |
| 8 | 2.4526 | 1.4351 | 1.535 / 56.11 | element 4, asphere |
| 9 | -0.9719 | 0.05 | air | asphere |
| 10 | -0.8747 | 0.4 | 1.661 / 20.37 | element 5, asphere |
| 11 | -1.7068 | 0.2 | air | asphere |
| 12 | infinity | 0.61 | 1.517 / 64.17 |  |
| 13 | infinity | 1.9288 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -5.082356E-02 | 1.777444E-02 | -4.110065E-03 | 3.49333E-04 | 4.412087E-05 | -7.720963E-06 | 0 |
| 4 | 0 | -9.627426E-02 | 6.549374E-02 | -1.56397E-01 | 2.167895E-01 | -1.722172E-01 | 6.959889E-02 | -1.150863E-02 |
| 8 | 0 | 2.510352E-03 | -1.483589E-02 | 5.027399E-03 | -1.533507E-02 | 5.059361E-03 | 0 | 0 |
| 9 | -0.6138031 | 2.235117E-01 | -1.521749E-01 | 1.546808E-01 | -8.976253E-02 | 2.687672E-02 | -2.893949E-03 | 0 |
| 10 | -0.9152282 | 2.075226E-01 | -1.600989E-01 | 2.329474E-01 | -1.6643E-01 | 6.082811E-02 | -9.278886E-03 | 0 |
| 11 | -0.5327844 | 7.351707E-02 | -9.952516E-03 | 3.833259E-02 | -1.123927E-02 | -5.114294E-03 | 4.933013E-03 | -1.282151E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 1.85 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
