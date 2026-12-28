# Miniature camera lens, 6 elements, 4.76 mm, f/2.4

- lens: US9417434B1/embodiment-9
- source: US9417434B1
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.76
- f_number: 2.4
- half_field_deg: 24.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.76 mm at f/2.4, with a half field of 24.7 degrees.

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
- Half field: 24.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop |
| 2 | 1.88 | 0.797 | 1.535 / 55.7 | element 1, asphere |
| 3 | -78.921 | 0.261 | air | asphere |
| 4 | 4.467 | 0.257 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.883 | 0.383 | air | asphere |
| 6 | 10.363 | 0.91 | 1.535 / 56.3 | element 3, asphere |
| 7 | -5.015 | 0.677 | air | asphere |
| 8 | -0.654 | 0.33 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.767 | 0.07 | air | asphere |
| 10 | 2.576 | 0.683 | 1.65 / 21.4 | element 5, asphere |
| 11 | 1.34 | 0.189 | air | asphere |
| 12 | -23.341 | 0.48 | 1.544 / 55.9 | element 6, asphere |
| 13 | -2.975 | 0.3 | air | asphere |
| 14 | infinity | 0.372 | 1.517 / 64.2 |  |
| 15 | infinity | 0.182 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.12614 | -5.9892E-03 | -5.5965E-03 | -3.6381E-03 | -4.5734E-03 | 2.8097E-03 | -2.5427E-03 |
| 3 | -1 | -2.5474E-02 | 1.1942E-03 | -1.4582E-02 | -5.5662E-03 | 9.0434E-03 | -3.6484E-03 |
| 4 | -44.726 | -4.7831E-02 | 7.0042E-02 | -5.2863E-02 | 2.5687E-02 | -2.3412E-04 | -2.2074E-03 |
| 5 | -7.2847 | 6.7467E-03 | 5.8405E-02 | -1.4313E-02 | -1.4727E-02 | 3.9184E-02 | -9.5059E-03 |
| 6 | -1 | -6.5162E-02 | -2.9924E-03 | 4.8676E-03 | 1.457E-03 | -7.5007E-03 | 1.3769E-02 |
| 7 | 10.356 | -4.7689E-02 | -3.5293E-03 | 4.2016E-03 | 2.3787E-04 | 8.4033E-04 | 5.6982E-04 |
| 8 | -2.2098 | 2.8435E-03 | -4.3397E-02 | 2.2611E-02 | -6.9699E-03 | 2.5062E-03 | -1.1662E-03 |
| 9 | -2.9926 | 5.7673E-02 | -3.1872E-02 | 1.0196E-02 | -1.7188E-03 | -1.2574E-04 | 8.9558E-06 |
| 10 | -7.1941 | -5.7769E-02 | 1.7666E-02 | -9.479E-03 | 1.1639E-03 | 3.6082E-04 | -7.4685E-05 |
| 11 | -16.609 | -3.554E-02 | -1.9077E-03 | 1.2637E-03 | -3.6488E-04 | 6.2574E-05 | -4.1047E-06 |
| 12 | 38.813 | 1.3175E-02 | 2.6087E-03 | -9.3044E-04 | 2.4588E-05 | 1.2678E-05 | -6.899E-07 |
| 13 | -70.43 | 6.1675E-02 | -1.6175E-02 | 2.0429E-03 | -2.2774E-05 | -3.2308E-05 | 3.2216E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.76 | mm | 0.019 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.44 | mm | 0.0275 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.21 | mm | 0.0417 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.46 | mm | 0.0517 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 282.82 | mm | 2.26 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.49 | mm | 0.0439 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.22 | mm | 0.0498 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
