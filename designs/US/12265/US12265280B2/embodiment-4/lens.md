# Miniature camera lens, 7 elements, 5.997 mm, f/1.79

- lens: US12265280B2/embodiment-4
- source: US12265280B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.997
- f_number: 1.79
- half_field_deg: 43.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 7 elements and 14 aspheric surfaces. The focal length is 5.997 mm at f/1.79, with a half field
of 43.4 degrees.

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
- Half field: 43.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.654 | air | stop in the patent, stop |
| 2 | 2.204 | 1.005 | 1.4959 / 81.65 | 1 in the patent, element 1, asphere |
| 3 | 7.43 | 0.254 | air | 2 in the patent, asphere |
| 4 | 12.929 | 0.237 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 7.576 | 0.415 | air | 4 in the patent, asphere |
| 6 | -345.614 | 0.268 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | -147.126 | 0.241 | air | 6 in the patent, asphere |
| 8 | -246.416 | 0.408 | 1.5346 / 55.69 | 7 in the patent, element 4, asphere |
| 9 | -1049.998 | 0.525 | air | 8 in the patent, asphere |
| 10 | 4.797 | 0.349 | 1.5672 / 37.28 | 9 in the patent, element 5, asphere |
| 11 | 4.532 | 0.467 | air | 10 in the patent, asphere |
| 12 | 3.22 | 0.509 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | 17.766 | 0.981 | air | 12 in the patent, asphere |
| 14 | -2.114 | 0.426 | 1.5346 / 55.69 | 13 in the patent, element 7, asphere |
| 15 | -179.685 | 0.305 | air | 14 in the patent, asphere |
| 16 | infinity | 0.11 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.314 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.74226 | 4.8629E-03 | 1.528E-02 | -2.8488E-02 | 3.5097E-02 | -2.6543E-02 | 1.2552E-02 | -3.6082E-03 |
| 3 | -72.006 | 1.7015E-02 | -9.7183E-03 | 1.7674E-03 | 4.6509E-03 | -5.9415E-03 | 3.5073E-03 | -1.1559E-03 |
| 4 | 47.677 | -5.1382E-03 | 2.156E-03 | 1.1849E-02 | -1.9101E-02 | 1.8568E-02 | -1.1517E-02 | 4.4457E-03 |
| 5 | 18.175 | -1.3746E-04 | 5.4941E-03 | 1.0239E-02 | -2.3788E-02 | 3.2848E-02 | -2.7569E-02 | 1.3922E-02 |
| 6 | -120 | -2.3445E-02 | -1.8778E-02 | 2.8894E-02 | -2.7826E-02 | 1.3539E-02 | -6.2238E-04 | -2.6832E-03 |
| 7 | -98.998 | -2.1764E-02 | -3.0904E-02 | 6.4386E-02 | -9.2903E-02 | 8.7129E-02 | -5.1591E-02 | 1.8599E-02 |
| 8 | 204.4 | -2.6218E-02 | -9.1463E-03 | 1.9211E-02 | -3.7995E-02 | 3.9906E-02 | -2.4624E-02 | 8.9313E-03 |
| 9 | 99 | -4.0893E-02 | 2.5137E-02 | -3.3248E-02 | 2.8359E-02 | -1.7592E-02 | 7.408E-03 | -1.9743E-03 |
| 10 | -5.8995 | -8.4938E-02 | 5.0838E-02 | -2.984E-02 | 1.4058E-02 | -5.6748E-03 | 1.7028E-03 | -3.4086E-04 |
| 11 | -14.573 | -9.9893E-02 | 4.8071E-02 | -2.1286E-02 | 7.9677E-03 | -2.4136E-03 | 5.0847E-04 | -6.5242E-05 |
| 12 | -1.7625 | -2.4063E-02 | -3.057E-03 | -1.0286E-04 | 1.3766E-04 | -6.9982E-06 | -1.2857E-06 | 1.6825E-07 |
| 13 | 7.8705 | 2.8104E-02 | -1.5719E-02 | 2.6857E-03 | -1.3494E-04 | -2.8779E-05 | 6.2669E-06 | -5.3871E-07 |
| 14 | -2.4166 | -1.6136E-02 | 5.0774E-03 | -4.2818E-04 | 2.1571E-06 | 2.109E-06 | -1.6627E-07 | 6.1135E-09 |
| 15 | -117.75 | -2.165E-02 | 6.8742E-03 | -1.6559E-03 | 2.4125E-04 | -2.1307E-05 | 1.1567E-06 | -3.7732E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 5.7696E-04 | -3.9422E-05 |
| 3 | 2.0535E-04 | -1.5511E-05 |
| 4 | -9.5537E-04 | 8.6539E-05 |
| 5 | -3.8455E-03 | 4.5814E-04 |
| 6 | 1.3214E-03 | -2.0956E-04 |
| 7 | -3.6298E-03 | 2.8674E-04 |
| 8 | -1.7186E-03 | 1.3399E-04 |
| 9 | 3.0046E-04 | -1.9643E-05 |
| 10 | 3.9518E-05 | -1.947E-06 |
| 11 | 4.5178E-06 | -1.2933E-07 |
| 12 | -7.4323E-09 | 1.1741E-10 |
| 13 | 2.2443E-08 | -3.6993E-10 |
| 14 | -1.156E-10 | 9.1006E-13 |
| 15 | 6.7863E-10 | -5.178E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.997 | mm | 0.024 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.922 | mm | 0.0474 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -27.472 | mm | 0.22 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 382.991 | mm | 3.06 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -599.827 | mm | 4.8 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -274.922 | mm | 2.2 | printed | TABLE-US-00013 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 7.105 | mm | 0.0568 | printed | TABLE-US-00013 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.988 | mm | 0.0319 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.4 deg | 6.015 | mm | 0.12 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element2` (calculated -27.8046), `f_element3` (calculated 387.357):
  computed at the patent's 550 nm 'd line', not with the listed d-line indices.
- **Doubtful value** `ih` (calculated 5.88841): not a file error; the failed/odd value is a
  ray-trace failure. A robust trace gives 5.89 at the printed half field against IH 6.015.
