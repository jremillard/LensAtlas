# Camera lens, 7 elements, 20.214 mm, f/1.4

- lens: US10162157B2/embodiment-3
- source: US10162157B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.214
- f_number: 1.4
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 20.214 mm at
f/1.4, with a half field of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -3.796 | air | stop |
| 2 | 8.268426898 | 5.461 | 1.565 / 58 | element 1, asphere |
| 3 | -147.575233 | 0.05 | air | asphere |
| 4 | 13.07739329 | 1.787 | 1.55 / 56.5 | element 2, asphere |
| 5 | 26.87055288 | 0.541 | air | asphere |
| 6 | -99.53025223 | 0.653 | 1.661 / 20.4 | element 3, asphere |
| 7 | 7.146444034 | 1.093 | air | asphere |
| 8 | 18.48849942 | 0.3 | 1.661 / 20.4 | element 4, asphere |
| 9 | 73.34135708 | 1.807 | air | asphere |
| 10 | -40.40964071 | 0.868 | 1.661 / 20.4 | element 5, asphere |
| 11 | -36.54717581 | 2.517 | air | asphere |
| 12 | -468.8907206 | 2.231 | 1.661 / 20.4 | element 6, asphere |
| 13 | -14.47433085 | 1.392 | air | asphere |
| 14 | -6.008669589 | 0.3 | 1.565 / 54.5 | element 7, asphere |
| 15 | -19.74823365 | 0.5 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 1.813 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.1026013 | -1.724565E-05 | -7.504134E-07 | 6.222329E-09 | -3.447995E-10 |
| 3 | 24.97493 | 1.635694E-04 | -1.012046E-06 | 1.559585E-08 | 1.420786E-11 |
| 4 | 0.03915355 | -2.152556E-04 | 3.830575E-06 | 6.203744E-08 | 2.921455E-09 |
| 5 | 3.585342 | -3.702914E-05 | -4.990056E-06 | 2.189076E-07 | -2.244198E-09 |
| 6 | -50 | 3.968079E-04 | -4.595278E-06 | -1.768004E-07 | 5.759497E-09 |
| 7 | 0.7423193 | -1.026346E-03 | 1.112878E-05 | -1.597546E-06 | 1.454611E-08 |
| 8 | 4.379919 | -1.122137E-04 | -1.407946E-06 | -8.776235E-08 | -3.124369E-08 |
| 9 | 50 | 8.692793E-04 | 1.781497E-05 | 3.958425E-08 | 3.182176E-08 |
| 10 | 43.94348 | -9.57701E-04 | -4.213231E-06 | 5.543165E-07 | -3.107886E-08 |
| 11 | 46.61528 | -1.191368E-03 | -3.848471E-06 | 4.884742E-07 | -2.261991E-08 |
| 12 | 50 | -7.86033E-04 | -2.697539E-05 | -8.972225E-08 | -7.461242E-09 |
| 13 | -15.26903 | -6.123621E-04 | -1.219225E-05 | -6.019655E-08 | 6.910161E-10 |
| 14 | -4.404138 | -1.828619E-04 | 3.528622E-06 | -1.396472E-08 | 8.636526E-11 |
| 15 | -38.37931 | -3.177269E-04 | -2.168652E-06 | -5.038732E-08 | 3.280701E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.2142 | mm | 0.0809 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.992 | mm | 0.112 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 44.138 | mm | 0.353 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.975 | mm | 0.0798 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 36.992 | mm | 0.296 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 526.145 | mm | 4.21 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 22.355 | mm | 0.179 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -15.356 | mm | 0.123 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element3` (calculated -10.0628), `f_element4` (calculated 37.3169),
  `f_element5` (calculated 530.974), `f_element6` (calculated 22.5511): printed focal lengths are
  computed at the 555 nm reference wavelength; the table's low-Abbe index is a d-line value.
