# Miniature camera lens, 6 elements, 4.351 mm, f/2.2

- lens: US10613298B2/embodiment-1
- source: US10613298B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.351
- f_number: 2.2
- half_field_deg: 41.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.351 mm at f/2.2, with a half field of
41.7 degrees.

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
- Half field: 41.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.983 | 0.451 | 1.713 / 53.87 | 1 in the patent, element 1, asphere |
| 3 | 7.25 | 0.05 | air | 2 in the patent, asphere |
| 4 | 7.306 | 0.282 | 1.6448 / 22.44 | 3 in the patent, element 2, asphere |
| 5 | 3.317 | 0.36 | air | 4 in the patent, asphere |
| 6 | -34.09 | 0.769 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -4.559 | 0.274 | air | 6 in the patent, asphere |
| 8 | -4.255 | 0.352 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | -14.203 | 0.36 | air | 8 in the patent, asphere |
| 10 | 2.921 | 0.553 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -11.347 | 0.735 | air | 10 in the patent, asphere |
| 12 | -1.451 | 0.272 | 1.713 / 53.87 | 11 in the patent, element 6, asphere |
| 13 | -6.576 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.14 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.58356 | 1.7997E-04 | -4.7376E-03 | -2.3614E-02 | -2.628E-03 | -8.6147E-03 | 7.4042E-03 | -9.3346E-03 |
| 3 | 11.188 | -1.2946E-01 | 8.7407E-02 | -3.7689E-02 | -3.4357E-02 | 9.3847E-03 | 6.5047E-03 | -5.0114E-03 |
| 4 | 31.434 | -1.5158E-01 | 1.9162E-01 | -5.8173E-02 | -2.7098E-02 | 1.069E-02 | 1.4604E-02 | -8.3453E-03 |
| 5 | 5.474 | -3.4011E-02 | 7.2101E-02 | -2.7239E-02 | 1.9572E-02 | -3.2875E-02 | 4.4563E-02 | -1.8243E-02 |
| 6 | 0 | -6.3989E-02 | -1.3081E-02 | -1.4954E-02 | -1.2132E-02 | 3.525E-02 | -1.7915E-02 | 1.9008E-02 |
| 7 | -33.785 | -7.7035E-02 | -1.697E-02 | 1.1895E-02 | 6.5607E-03 | -1.3451E-02 | 9.1031E-03 | -1.1216E-03 |
| 8 | -53.108 | -1.2624E-01 | 7.2115E-02 | -1.3606E-02 | -3.9685E-04 | 2.4319E-03 | -1.2706E-03 | 1.1362E-04 |
| 9 | -110.11 | -1.194E-01 | 5.968E-02 | -1.3245E-03 | -2.1541E-03 | -3.2584E-04 | 1.1455E-04 | -3.793E-07 |
| 10 | -3.6788 | -6.4529E-02 | 4.5994E-03 | -6.5132E-04 | -9.9552E-04 | 6.0941E-04 | -1.8813E-04 | 1.8889E-05 |
| 11 | 0 | 3.0758E-02 | -2.9969E-02 | 9.0427E-03 | -1.5822E-03 | 1.694E-04 | -1.6443E-05 | 1.1864E-06 |
| 12 | -1.7205 | 2.2042E-02 | -1.5705E-02 | 5.8173E-03 | -9.9019E-04 | 8.9653E-05 | -4.2315E-06 | 8.3629E-08 |
| 13 | -14.414 | 5.0881E-03 | -8.2606E-03 | 2.655E-03 | -5.1156E-04 | 5.2735E-05 | -2.6551E-06 | 5.9824E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.351 | mm | 0.0174 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.7 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
