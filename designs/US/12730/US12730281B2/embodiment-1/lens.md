# Camera lens, 4 elements, 13.81 mm, f/2.55

- lens: US12730281B2/embodiment-1
- source: US12730281B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.81
- f_number: 2.55
- half_field_deg: 16
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing system lens assembly,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 13.81 mm at f/2.55, with a half field of 16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4 | air |  |
| 2 | 7.0103 | 1.228 | 1.806 / 40.7 | element 1, asphere |
| 3 | -6.2637 | 0.362 | air | asphere |
| 4 | -4.9935 | 0.3 | 1.544 / 56 | element 2, asphere |
| 5 | 29.916 | 0.199 | air | asphere |
| 6 | infinity | -0.045 | air | stop |
| 7 | 18.6735 | 0.29 | 1.669 / 19.5 | element 3, asphere |
| 8 | 3.7598 | 0.6 | air | asphere |
| 9 | 204.6246 | 0.383 | 1.534 / 56 | element 4, asphere |
| 10 | -7.9276 | 0.268 | air | asphere |
| 11 | infinity | 15.832 | 1.697 / 55.5 |  |
| 12 | infinity | 0.1 | air |  |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.485 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.35589 | -2.652405E-04 | 1.6113259E-05 | -9.5950369E-05 | 3.2308574E-05 | -4.7244191E-06 | 1.3495235E-07 | 3.4038227E-08 |
| 3 | -0.0368744 | 9.9293651E-03 | -1.4028009E-03 | 7.8049987E-05 | 4.3483635E-05 | -1.7368608E-05 | 3.0042081E-06 | -2.7792819E-07 |
| 4 | -35.6796 | 2.9750659E-02 | -2.9030899E-02 | 2.6429145E-02 | -1.684059E-02 | 7.2183118E-03 | -2.118886E-03 | 4.2710083E-04 |
| 5 | 81.3082 | 7.2630774E-02 | -1.0780374E-01 | 1.0515097E-01 | -6.6108788E-02 | 2.7538506E-02 | -7.9470025E-03 | 1.6300342E-03 |
| 7 | 28.3431 | -6.2932714E-03 | -5.7794766E-02 | 9.0710202E-02 | -7.0315991E-02 | 3.4407192E-02 | -1.1471479E-02 | 2.6719196E-03 |
| 8 | -4.7484 | -3.1388162E-02 | -1.0020397E-02 | 4.322359E-02 | -4.3415959E-02 | 2.5690503E-02 | -1.0146111E-02 | 2.7772316E-03 |
| 9 | 96.9125 | -1.4161964E-02 | -4.1837686E-03 | 6.3650063E-03 | -3.9978395E-03 | 1.5092315E-03 | -3.2014462E-04 | 3.3257042E-05 |
| 10 | 2.38362 | -1.7417218E-03 | -4.3471931E-03 | 5.9006929E-03 | -4.2588406E-03 | 1.9948431E-03 | -5.7939437E-04 | 1.0186401E-04 |

| surface | A18 | A20 | A22 | A24 |
|---|---|---|---|---|
| 2 | -3.2133944E-09 | 7.1134565E-11 | 0 | 0 |
| 3 | 1.3394433E-08 | -2.7121642E-10 | 0 | 0 |
| 4 | -5.8015729E-05 | 5.0648713E-06 | -2.5620993E-07 | 5.6995751E-09 |
| 5 | -2.3674892E-04 | 2.3300619E-05 | -1.3920114E-06 | 3.7888844E-08 |
| 7 | -4.3068284E-04 | 4.5865999E-05 | -2.8991875E-06 | 8.2144899E-08 |
| 8 | -5.2545597E-04 | 6.581704E-05 | -4.9001736E-06 | 1.6316551E-07 |
| 9 | -5.6779975E-07 | -1.1608561E-07 | 0 | 0 |
| 10 | -9.7918281E-06 | 3.8700799E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.81 | mm | 0.0552 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.28 | mm | 0.0342 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.84 | mm | 0.0627 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.09 | mm | 0.0567 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.29 | mm | 0.114 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
