# Camera lens, 5 elements, 11.01 mm, f/2.95

- lens: US10310230B2/embodiment-5
- source: US10310230B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.01
- f_number: 2.95
- half_field_deg: 14.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 11.01 mm at f/2.95, with a half field of 14.6 degrees.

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
- Half field: 14.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.329 | air | stop |
| 2 | 3.919 | 2.2 | 1.545 / 56.1 | element 1, asphere |
| 3 | -4.231 | 0.129 | air | asphere |
| 4 | -3.116 | 0.23 | 1.614 / 26 | element 2, asphere |
| 5 | 7.293 | 0.641 | air | asphere |
| 6 | 3.378 | 0.483 | 1.671 / 19.3 | element 3, asphere |
| 7 | 3.105 | 0.414 | air | asphere |
| 8 | infinity | -0.303 | air |  |
| 9 | 3.932 | 1.798 | 1.661 / 20.3 | element 4, asphere |
| 10 | -451.671 | 0.619 | air | asphere |
| 11 | -138.559 | 0.626 | 1.614 / 26 | element 5, asphere |
| 12 | 5.021 | 1.26 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 2.888 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.38629 | -1.7738E-03 | 3.9844E-04 | -3.0914E-04 | 5.9167E-05 | -8.6203E-06 | 0 | 0 |
| 3 | -7.2927 | 7.2351E-03 | 8.0146E-03 | -1.3651E-02 | 6.5039E-03 | -1.4753E-03 | 1.3463E-04 | 0 |
| 4 | -1.937 | 3.7326E-02 | -1.154E-02 | 4.2187E-04 | 4.6932E-04 | 1.9023E-04 | -1.783E-04 | 3.0571E-05 |
| 5 | -4.2233 | -6.8981E-03 | -1.1048E-02 | 1.7635E-02 | -1.006E-02 | 3.7263E-03 | -8.9241E-04 | 9.6825E-05 |
| 6 | -7.2439 | -3.6793E-02 | 3.7108E-03 | 6.4597E-03 | -1.7412E-03 | 9.6069E-05 | 9.6253E-06 | 0 |
| 7 | -0.35029 | -9.0544E-02 | 9.434E-02 | -6.4501E-02 | 2.4614E-02 | -4.6211E-03 | 3.3216E-04 | 0 |
| 9 | 1.5471 | -4.3639E-02 | 8.4042E-02 | -6.4106E-02 | 2.4129E-02 | -4.5316E-03 | 3.3528E-04 | 0 |
| 10 | 50 | -3.4595E-03 | 2.0594E-02 | -1.0794E-02 | 3.9613E-03 | -1.0495E-03 | 1.8277E-04 | 0 |
| 11 | 50 | -7.7822E-02 | 3.2145E-02 | -1.0568E-02 | 1.6093E-03 | 7.467E-05 | 0 | 0 |
| 12 | 4.8264 | -6.9243E-02 | 2.4434E-02 | -8.6822E-03 | 1.8208E-03 | -1.7601E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.01 | mm | 0.044 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.13 | mm | 0.033 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.53 | mm | 0.0282 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -199.25 | mm | 1.59 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.91 | mm | 0.0473 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.88 | mm | 0.063 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
