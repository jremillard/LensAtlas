# Miniature camera lens, 6 elements, 4.33 mm, f/2.2

- lens: US9557532B2/embodiment-1
- source: US9557532B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.33
- f_number: 2.2
- half_field_deg: 32.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.33 mm at f/2.2, with a half field of 32.1 degrees.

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
- Half field: 32.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.237 | air | stop |
| 2 | 1.855 | 0.561 | 1.535 / 55.7 | element 1, asphere |
| 3 | -9.019 | 0.03 | air | asphere |
| 4 | 2.105 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.278 | 0.346 | air | asphere |
| 6 | -3.334 | 0.457 | 1.53 / 55.8 | element 3, asphere |
| 7 | -2.509 | 0.021 | air | asphere |
| 8 | 2.403 | 0.256 | 1.544 / 55.9 | element 4, asphere |
| 9 | 3.123 | 0.258 | air | asphere |
| 10 | -1.548 | 0.489 | 1.65 / 21.4 | element 5, asphere |
| 11 | -1.994 | 0.445 | air | asphere |
| 12 | 2.281 | 0.538 | 1.53 / 55.8 | element 6, asphere |
| 13 | 1.634 | 0.7 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.523 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.2459 | -1.8945E-05 | -6.2094E-03 | 3.8345E-03 | -6.3266E-02 | 9.4009E-02 | -5.8433E-02 | 0 |
| 3 | -90 | -3.2886E-02 | 1.0465E-01 | -1.4585E-01 | 1.9972E-02 | 4.3283E-02 | -2.883E-02 | 0 |
| 4 | -12.615 | -4.7884E-02 | 6.3203E-02 | -1.0332E-02 | -1.0813E-01 | 5.1147E-02 | 1.1229E-02 | 0 |
| 5 | -3.8549 | -2.6848E-02 | -7.9173E-03 | 1.1077E-01 | -2.3653E-01 | 1.4616E-01 | -1.2848E-02 | 0 |
| 6 | -41.326 | 1.4211E-02 | -4.4109E-02 | 7.6527E-02 | 7.5126E-03 | 2.0244E-03 | 0 | 0 |
| 7 | -21.711 | -7.3659E-02 | 4.786E-02 | 4.7931E-02 | -1.9401E-02 | 3.25E-03 | 0 | 0 |
| 8 | -4.7161 | -1.3628E-01 | -7.468E-03 | 6.4602E-03 | -6.57E-02 | 1.9689E-02 | 6.3824E-02 | -6.7805E-02 |
| 9 | -6.6469 | -5.1368E-02 | -4.2785E-02 | 5.0975E-03 | 8.7719E-03 | -6.0531E-03 | 1.7198E-03 | 0 |
| 10 | -7.9572 | 1.9576E-02 | -2.6742E-02 | 8.5962E-02 | -4.8001E-02 | 7.1044E-03 | 3.3272E-03 | -2.52E-03 |
| 11 | -0.59912 | 8.8923E-02 | -4.7282E-02 | 3.1665E-02 | 1.0429E-02 | -4.8899E-03 | -3.949E-03 | 1.3597E-03 |
| 12 | -6.1347 | -1.9757E-01 | 9.4988E-02 | -6.4935E-02 | 3.8628E-02 | -1.2251E-02 | 1.8969E-03 | -1.1476E-04 |
| 13 | -6.5357 | -1.1121E-01 | 3.6453E-02 | -1.4221E-02 | 4.4849E-03 | -9.0047E-04 | 1.0066E-04 | -5.0811E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.33 | mm | 0.0173 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.93 | mm | 0.0234 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.65 | mm | 0.0452 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.04 | mm | 0.128 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 17.01 | mm | 0.136 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -18.76 | mm | 0.15 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -15.25 | mm | 0.122 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
