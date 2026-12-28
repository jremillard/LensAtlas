# Camera lens, 5 elements, 10.63 mm, f/2.6

- lens: US10545315B2/embodiment-5
- source: US10545315B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.63
- f_number: 2.6
- half_field_deg: 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 10.63 mm at f/2.6, with a half field of 15.1 degrees.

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
- Half field: 15.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.822 | air | stop |
| 2 | 2.777 | 1.46 | 1.545 / 56.1 | element 1, asphere |
| 3 | -56.414 | 0.163 | air | asphere |
| 4 | -12.212 | 0.35 | 1.65 / 21.5 | element 2, asphere |
| 5 | 6.857 | 1.104 | air | asphere |
| 6 | 7.505 | 1.147 | 1.661 / 20.3 | element 3, asphere |
| 7 | -8.063 | 0.152 | air | asphere |
| 8 | -4.297 | 0.35 | 1.65 / 21.5 | element 4, asphere |
| 9 | -29.279 | 1.368 | air | asphere |
| 10 | -2.945 | 0.353 | 1.544 / 56 | element 5, asphere |
| 11 | -6.183 | 0.2 | air | asphere |
| 12 | infinity | 1.21 | air |  |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 1.67 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.10085 | -1.6373E-03 | -2.5578E-04 | 2.1467E-04 | -2.1877E-04 | 6.71E-05 | -7.9093E-06 | 0 |
| 3 | -88.285 | 1.5529E-02 | -1.4081E-02 | 5.6798E-03 | -9.1757E-04 | -3.0022E-05 | 1.4775E-05 | 0 |
| 4 | 18.008 | 4.9104E-02 | -3.4273E-02 | 1.5477E-02 | -3.4125E-03 | 1.9087E-04 | 2.2587E-05 | 0 |
| 5 | -12.653 | 4.4573E-02 | -1.88E-02 | 4.5619E-03 | 2.2085E-03 | -1.598E-03 | 2.5802E-04 | 0 |
| 6 | -12.999 | -1.269E-02 | -2.0317E-03 | -4.7841E-03 | 4.4446E-03 | -1.7841E-03 | 2.4215E-04 | 0 |
| 7 | -14.014 | -4.7043E-02 | -8.2687E-03 | 2.2468E-02 | -1.273E-02 | 3.1254E-03 | -2.932E-04 | 0 |
| 8 | -35.382 | 4.8117E-02 | 5.0751E-03 | -5.2636E-02 | 6.4163E-02 | -3.7305E-02 | 1.07E-02 | -1.2133E-03 |
| 9 | 40.736 | 1.4355E-01 | -6.7256E-03 | -7.5732E-02 | 9.4516E-02 | -5.8658E-02 | 1.8878E-02 | -2.4621E-03 |
| 10 | 1.309 | 1.8383E-02 | -6.5361E-03 | -8.159E-03 | 9.8842E-03 | -4.9333E-03 | 1.204E-03 | -1.2283E-04 |
| 11 | 9.6966 | 3.7337E-03 | -1.1946E-02 | 5.7353E-03 | -2.8746E-03 | 1.1103E-03 | -2.5463E-04 | 2.3203E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.63 | mm | 0.0425 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.9 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.7 | mm | 0.0536 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.06 | mm | 0.0485 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.79 | mm | 0.0623 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.75 | mm | 0.086 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
