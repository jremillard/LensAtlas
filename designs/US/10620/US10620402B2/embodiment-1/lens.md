# Miniature camera lens, 7 elements, 3.679 mm, f/1.9

- lens: US10620402B2/embodiment-1
- source: US10620402B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.679
- f_number: 1.9
- half_field_deg: 38.01
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.679 mm at f/1.9, with a half field of
38.01 degrees.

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
- Half field: 38.01 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.235 | air | stop in the patent, stop |
| 2 | 2.112 | 0.467 | 1.713 / 53.8 | 1 in the patent, element 1, asphere |
| 3 | 5.472 | 0.02 | air | 2 in the patent, asphere |
| 4 | 2.533 | 0.246 | 1.661 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.099 | 0.469 | air | 4 in the patent, asphere |
| 6 | -7.353 | 0.226 | 1.64 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | -6.206 | 0.016 | air | 6 in the patent, asphere |
| 8 | -14.681 | 0.975 | 1.545 / 54.6 | 7 in the patent, element 4, asphere |
| 9 | -238.343 | 0.024 | air | 8 in the patent, asphere |
| 10 | 11.328 | 0.255 | 1.64 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | 3.927 | 0.129 | air | 10 in the patent, asphere |
| 12 | 2.326 | 0.543 | 1.713 / 53.8 | 11 in the patent, element 6, asphere |
| 13 | -6 | 0.589 | air | 12 in the patent, asphere |
| 14 | -11.83704843 | 0.245 | 1.535 / 56.1 | 13 in the patent, element 7, asphere |
| 15 | 1.847720845 | 0.236 | air | 14 in the patent, asphere |
| 16 | infinity | 0.11 | 1.713 / 53.83 | 15 in the patent |
| 17 | infinity | 0.486 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.16308 | -3.4164E-04 | 1.3008E-01 | -5.1331E-01 | 1.2695E+00 | -1.9529E+00 | 1.9191E+00 | -1.1453E+00 |
| 3 | -378.31 | -6.5354E-02 | 3.2803E-01 | -9.3465E-01 | 2.4918E+00 | -4.9418E+00 | 6.4675E+00 | -5.2683E+00 |
| 4 | -52.423 | -8.1686E-02 | 3.783E-01 | -1.6215E+00 | 5.7378E+00 | -1.3846E+01 | 2.1335E+01 | -2.0181E+01 |
| 5 | 2.1978 | -1.5045E-01 | 4.2005E-02 | -6.4513E-02 | 2.7575E-01 | -8.6773E-01 | 1.0946E+00 | -5.7495E-01 |
| 6 | 0 | -1.4384E-01 | -7.4551E-02 | -2.8671E-04 | 1.0109E-01 | -2.9496E-01 | 2.3975E-01 | 3.9138E-02 |
| 7 | -128.12 | -6.5458E-02 | -2.5004E-01 | 5.2339E-01 | -1.4166E+00 | 3.2597E+00 | -4.7733E+00 | 4.1498E+00 |
| 8 | -4167.4 | 4.2944E-02 | -1.0148E-01 | 4.35E-02 | -5.0241E-03 | 1.288E-02 | -5.8748E-03 | 0 |
| 9 | 20996 | -1.993E-01 | 3.143E-02 | -3.6776E-03 | 7.1368E-03 | -4.0424E-03 | 1.008E-03 | 0 |
| 10 | 0 | -2.0635E-01 | 6.5309E-02 | -7.0646E-03 | 4.4274E-03 | 4.3017E-04 | -5.0313E-04 | 0 |
| 11 | -116.9 | -1.2621E-01 | 8.6735E-02 | -7.5471E-02 | 8.5021E-02 | -5.7314E-02 | 1.9953E-02 | -2.7769E-03 |
| 12 | -45.682 | 1.2803E-01 | -3.1193E-01 | 4.1527E-01 | -3.559E-01 | 1.8351E-01 | -5.4484E-02 | 8.1359E-03 |
| 13 | 0 | 5.5502E-02 | -1.6628E-03 | -1.8696E-02 | 6.695E-03 | -4.9244E-04 | -2.3028E-04 | 5.6925E-05 |
| 14 | 22.772 | -2.3277E-01 | 1.3505E-01 | -4.3083E-02 | 8.0926E-03 | -7.0084E-04 | 5.0157E-05 | -1.1573E-05 |
| 15 | -0.96475 | -2.6757E-01 | 1.6827E-01 | -8.1411E-02 | 2.6652E-02 | -5.5734E-03 | 6.923E-04 | -4.3608E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 3.6311E-01 | -4.1093E-02 |
| 3 | 2.4448E+00 | -4.9342E-01 |
| 4 | 1.068E+01 | -2.4136E+00 |
| 5 | -3.526E-02 | 1.1246E-01 |
| 6 | -1.0061E-01 | 4.4067E-02 |
| 7 | -1.9014E+00 | 3.5015E-01 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | -1.7658E-04 | 6.7217E-05 |
| 12 | -4.1669E-04 | -5.6845E-07 |
| 13 | -1.9742E-06 | -3.1633E-07 |
| 14 | -1.1493E-06 | 3.9779E-07 |
| 15 | 6.8971E-07 | 3.0801E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.679 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.544 | mm | 0.0364 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -23.74 | mm | 0.19 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 57.292 | mm | 0.458 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -28.661 | mm | 0.229 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.453 | mm | 0.0756 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.409 | mm | 0.0193 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.958 | mm | 0.0237 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.01 deg | 2.934 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `f_element2` (calculated -23.9317): printed f2 -23.74 is 0.8% off the value
  from the element's own data (n=1.661).
- **Doubtful value** `ih` (calculated 2.78892): the printed height is that without distortion.
