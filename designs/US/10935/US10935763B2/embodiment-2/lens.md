# Miniature camera lens, 6 elements, 4.087 mm, f/2.2

- lens: US10935763B2/embodiment-2
- source: US10935763B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.087
- f_number: 2.2
- half_field_deg: 43.47
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.087 mm at f/2.2, with a half field of
43.47 degrees.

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
- Half field: 43.47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop in the patent, stop |
| 2 | 1.988 | 0.46 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 10.868 | 0.04 | air | 2 in the patent, asphere |
| 4 | 5.558 | 0.24 | 1.8467 / 23.78 | 3 in the patent, element 2, asphere |
| 5 | 3.836 | 0.377 | air | 4 in the patent, asphere |
| 6 | -4.197 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -12.298 | 0.051 | air | 6 in the patent, asphere |
| 8 | 6.204 | 0.508 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -13.213 | 0.721 | air | 8 in the patent, asphere |
| 10 | -75.909 | 0.562 | 1.7292 / 54.68 | 9 in the patent, element 5, asphere |
| 11 | -2.435 | 0.832 | air | 10 in the patent, asphere |
| 12 | -1.581 | 0.33 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.752 | 0.145 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.18773 | 1.2693E-02 | 9.666E-03 | -1.7119E-02 | 1.7591E-02 | -3.0751E-03 | -2.0766E-03 | 1.2429E-03 |
| 3 | -330.48 | -2.8903E-03 | -4.0983E-03 | 2.407E-02 | -3.7959E-03 | -1.1281E-02 | 1.317E-02 | 4.8304E-04 |
| 4 | -49.639 | -3.4433E-02 | 2.0383E-03 | 1.7004E-02 | 8.0982E-03 | -5.9933E-03 | -7.0486E-03 | 5.9386E-03 |
| 5 | 1.0226 | -5.9675E-02 | -9.7853E-03 | 9.9861E-03 | -9.2276E-03 | -8.575E-03 | 6.364E-03 | -6.4455E-03 |
| 6 | 10.363 | -1.9045E-02 | -3.1316E-02 | -2.3479E-02 | 1.4615E-02 | -1.3878E-02 | -3.1766E-02 | 2.6242E-02 |
| 7 | 82.216 | -4.2619E-02 | 3.4179E-02 | 1.5345E-02 | -1.9685E-02 | 3.8044E-03 | -1.7892E-03 | 2.5831E-03 |
| 8 | -11.574 | -1.0189E-01 | 5.4107E-02 | -3.6651E-03 | -3.1992E-03 | -5.4095E-04 | 1.297E-04 | 1.8537E-04 |
| 9 | -179.46 | -6.9992E-02 | -1.087E-02 | 1.0753E-03 | 3.0857E-03 | -4.7155E-04 | -1.6694E-05 | 2.8988E-04 |
| 10 | 0 | -1.3625E-02 | 2.5404E-03 | -3.6275E-03 | 3.849E-04 | -5.5357E-06 | -1.1385E-06 | 4.1142E-06 |
| 11 | -0.23676 | 2.1584E-02 | 4.4973E-03 | -1.8748E-03 | 2.794E-04 | -1.4644E-06 | 1.3116E-07 | -1.9393E-07 |
| 12 | -3.0676 | -4.0011E-02 | 8.2527E-03 | 1.2873E-04 | -6.6127E-05 | -7.2473E-06 | 1.3625E-06 | -4.4176E-08 |
| 13 | 3.553 | -2.8654E-02 | 3.2705E-03 | -2.7389E-04 | 4.7346E-06 | -4.373E-06 | 8.1137E-07 | -4.0376E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.087 | mm | 0.0163 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
