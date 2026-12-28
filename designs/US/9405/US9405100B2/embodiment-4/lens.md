# Miniature camera lens, 6 elements, 3.52 mm, f/2.15

- lens: US9405100B2/embodiment-4
- source: US9405100B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.52
- f_number: 2.15
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.52 mm at f/2.15, with a
half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.24 | air | stop |
| 2 | 1.526 | 0.434 | 1.544 / 55.9 | element 1, asphere |
| 3 | 5.319 | 0.031 | air | asphere |
| 4 | 3.101 | 0.22 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.753 | 0.267 | air | asphere |
| 6 | 3.404 | 0.428 | 1.535 / 56.3 | element 3, asphere |
| 7 | 5.205 | 0.23 | air | asphere |
| 8 | -27.849 | 0.466 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.749 | 0.251 | air | asphere |
| 10 | -0.973 | 0.26 | 1.64 / 23.3 | element 5, asphere |
| 11 | -1.226 | 0.328 | air | asphere |
| 12 | 1.86 | 0.628 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.99 | 0.5 | air | asphere |
| 14 | infinity | 0.15 | 1.517 / 64.2 |  |
| 15 | infinity | 0.303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.27915 | 2.4313E-04 | 3.1291E-02 | -5.6249E-02 | -7.1236E-03 | 1.7068E-01 | -1.4769E-01 | 0 |
| 3 | -24.936 | -3.9606E-02 | 1.589E-01 | -1.7755E-01 | -4.4157E-02 | 7.5059E-02 | -6.9236E-02 | 0 |
| 4 | -27.594 | -5.3828E-02 | 1.6355E-01 | -1.2411E-01 | -1.8261E-01 | 7.6292E-02 | 2.7542E-02 | 0 |
| 5 | -5.8473 | 1.8334E-02 | 1.1594E-01 | 4.0035E-02 | -2.8123E-01 | 2.6344E-01 | -4.5915E-02 | 0 |
| 6 | -9.8578 | -7.0035E-02 | 2.1129E-02 | -2.9E-02 | 1.9761E-02 | -2.5108E-05 | 0 | 0 |
| 7 | -2.1118 | -9.1836E-02 | -3.2061E-04 | -8.2744E-02 | 2.543E-02 | 5.1347E-06 | 0 | 0 |
| 8 | -1 | -1.0058E-01 | -1.9692E-02 | 1.7002E-02 | -9.5874E-02 | -3.294E-02 | 2.01E-01 | -1.0135E-01 |
| 9 | 0.51039 | -2.9673E-02 | -2.4332E-02 | 2.1407E-02 | 5.2055E-02 | -4.6551E-03 | -1.0881E-02 | 0 |
| 10 | -4.1329 | -9.2923E-02 | -3.4662E-02 | 1.7437E-01 | -7.6455E-02 | -1.4777E-02 | 9.5556E-03 | -1.741E-03 |
| 11 | -0.702 | 1.4126E-01 | -5.1905E-02 | 1.9044E-02 | 1.3553E-02 | -4.4324E-03 | -4.5447E-03 | 1.516E-03 |
| 12 | -26.121 | -1.8872E-01 | 9.2722E-02 | -5.8075E-02 | 3.2738E-02 | -1.0149E-02 | 1.5541E-03 | -9.3289E-05 |
| 13 | -6.4224 | -7.1095E-02 | 2.9091E-02 | -1.1727E-02 | 3.4867E-03 | -6.6684E-04 | 6.9187E-05 | -2.8417E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.52 | mm | 0.0141 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.78 | mm | 0.0302 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.73 | mm | 0.0538 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 17 | mm | 0.136 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.47 | mm | 0.0278 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.3 | mm | 0.0984 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.21 | mm | 0.0417 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
