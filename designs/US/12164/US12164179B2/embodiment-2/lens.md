# Miniature camera lens, 7 elements, 7.127 mm, f/2.05

- lens: US12164179B2/embodiment-2
- source: US12164179B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.127
- f_number: 2.05
- half_field_deg: 41.08
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 7 elements and 14 aspheric surfaces. The focal length is 7.127 mm at f/2.05, with a half field
of 41.08 degrees.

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
- Half field: 41.08 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.706 | air | stop in the patent, stop |
| 2 | 2.317 | 1.023 | 1.4959 / 81.65 | 1 in the patent, element 1, asphere |
| 3 | 11.745 | 0.113 | air | 2 in the patent, asphere |
| 4 | 9.867 | 0.31 | 1.5835 / 30.27 | 3 in the patent, element 2, asphere |
| 5 | 5.022 | 0.515 | air | 4 in the patent, asphere |
| 6 | -13.775 | 0.403 | 1.5438 / 56.03 | 5 in the patent, element 3, asphere |
| 7 | -16.635 | 0.03 | air | 6 in the patent, asphere |
| 8 | 11.761 | 0.381 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 13.186 | 0.805 | air | 8 in the patent, asphere |
| 10 | -75.57 | 0.485 | 1.5661 / 37.71 | 9 in the patent, element 5, asphere |
| 11 | 139.202 | 0.324 | air | 10 in the patent, asphere |
| 12 | 3.723 | 0.959 | 1.5438 / 56.03 | 11 in the patent, element 6, asphere |
| 13 | 4.804 | 0.971 | air | 12 in the patent, asphere |
| 14 | -5.606 | 0.667 | 1.5438 / 56.03 | 13 in the patent, element 7, asphere |
| 15 | 53.39 | 0.335 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.2 | 15 in the patent |
| 17 | infinity | 0.374 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.22132 | 2.3218E-03 | -1.465E-02 | 2.5352E-02 | -2.6221E-02 | 1.6645E-02 | -6.653E-03 | 1.622E-03 |
| 3 | 0 | -4.5835E-03 | -1.2544E-02 | 2.7443E-02 | -2.8252E-02 | 1.7832E-02 | -7.1667E-03 | 1.7854E-03 |
| 4 | 0 | -1.5984E-02 | 7.7575E-03 | 6.6297E-03 | -1.1456E-02 | 1.0566E-02 | -6.1034E-03 | 2.1946E-03 |
| 5 | 0 | 7.4048E-03 | -4.7875E-02 | 1.4635E-01 | -2.3085E-01 | 2.2953E-01 | -1.4459E-01 | 5.6141E-02 |
| 6 | 0 | -2.5799E-03 | -2.0565E-02 | 5.2558E-02 | -8.5991E-02 | 8.3756E-02 | -5.1411E-02 | 1.9671E-02 |
| 7 | 0 | -1.1225E-01 | 2.818E-01 | -4.8618E-01 | 5.7612E-01 | -4.662E-01 | 2.4834E-01 | -8.2915E-02 |
| 8 | 0 | -1.203E-01 | 2.2412E-01 | -3.8246E-01 | 4.6435E-01 | -3.8404E-01 | 2.0762E-01 | -7.0009E-02 |
| 9 | 0 | -3.5511E-02 | 7.0871E-03 | -2.7283E-03 | 1.6996E-03 | -1.0522E-03 | 2.8103E-04 | 1.7286E-05 |
| 10 | 0 | 1.8586E-02 | -3.0995E-02 | 2.3183E-02 | -1.1974E-02 | 3.8599E-03 | -7.6648E-04 | 8.7274E-05 |
| 11 | 0 | 2.4267E-03 | -2.5105E-02 | 1.9271E-02 | -8.1611E-03 | 2.0843E-03 | -3.2722E-04 | 3.0987E-05 |
| 12 | -0.6319 | -2.3867E-02 | -1.492E-02 | 8.0515E-03 | -2.078E-03 | 3.155E-04 | -2.891E-05 | 1.5727E-06 |
| 13 | 0 | 3.0158E-03 | -1.8118E-02 | 6.7053E-03 | -1.4814E-03 | 2.106E-04 | -1.927E-05 | 1.0932E-06 |
| 14 | 0 | 1.9176E-02 | -2.0847E-02 | 5.5309E-03 | -7.3726E-04 | 5.9041E-05 | -2.9836E-06 | 9.3775E-08 |
| 15 | 0 | 1.8676E-02 | -1.743E-02 | 4.0682E-03 | -5.0154E-04 | 3.7845E-05 | -1.8159E-06 | 5.4308E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -2.2E-04 | 1.2474E-05 |
| 3 | -2.5066E-04 | 1.4878E-05 |
| 4 | -4.3666E-04 | 3.6252E-05 |
| 5 | -1.224E-02 | 1.1542E-03 |
| 6 | -4.2655E-03 | 4.0093E-04 |
| 7 | 1.5765E-02 | -1.3087E-03 |
| 8 | 1.3392E-02 | -1.1133E-03 |
| 9 | -1.7979E-05 | 1.9765E-06 |
| 10 | -4.7425E-06 | 7.0217E-08 |
| 11 | -1.6282E-06 | 3.653E-08 |
| 12 | -4.6919E-08 | 5.9362E-10 |
| 13 | -3.481E-08 | 4.7323E-10 |
| 14 | -1.6827E-09 | 1.322E-11 |
| 15 | -9.2548E-10 | 6.87E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.127 | mm | 0.0285 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.606 | mm | 0.0448 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.844 | mm | 0.143 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -154.538 | mm | 1.24 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 145.321 | mm | 1.16 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -86.037 | mm | 0.688 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 23.104 | mm | 0.185 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -9.262 | mm | 0.0741 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.08 deg | 6.247 | mm | 0.125 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `f_element4` (calculated 146.695): computed at 546/550 nm (the patent calls 550
  nm its d line), not with the listed d-line indices.
- **Doubtful value** `ih` (calculated 5.93733): the printed height is that without distortion.
