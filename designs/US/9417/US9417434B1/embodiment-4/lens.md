# Miniature camera lens, 6 elements, 3.52 mm, f/2.57

- lens: US9417434B1/embodiment-4
- source: US9417434B1
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.52
- f_number: 2.57
- half_field_deg: 29.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.52 mm at f/2.57, with a half field of 29.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.32 | 0.369 | 1.544 / 55.9 | element 1, asphere |
| 2 | -3.365 | 0.03 | air | asphere |
| 3 | infinity | 0.194 | air | stop |
| 4 | 3.528 | 0.53 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.47 | 0.113 | air | asphere |
| 6 | 3.432 | 0.596 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.588 | 0.534 | air | asphere |
| 8 | -2.929 | 0.4 | 1.64 / 23.3 | element 4, asphere |
| 9 | -3.249 | 0.195 | air | asphere |
| 10 | 2.371 | 0.57 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.995 | 0.236 | air | asphere |
| 12 | -43.29 | 0.3 | 1.544 / 55.9 | element 6, asphere |
| 13 | -5.286 | 0.2 | air | asphere |
| 14 | infinity | 0.248 | 1.517 / 64.2 |  |
| 15 | infinity | 0.133 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.49603 | -6.662E-02 | -1.6188E-02 | 2.9899E-02 | -1.0378E-01 | 1.0062E-01 | -6.3444E-02 |
| 2 | -1 | -9.0589E-02 | 1.4886E-01 | -1.5991E-01 | -1.2666E-01 | 3.3688E-01 | -2.0644E-01 |
| 4 | 13.183 | -2.3468E-01 | 2.7849E-01 | -4.1209E-01 | 4.9345E-02 | 3.4274E-01 | -3.9035E-01 |
| 5 | -6.2821 | -1.1473E-01 | 1.4583E-01 | -1.7985E-01 | 1.1253E-01 | -2.8277E-02 | -9.8233E-03 |
| 6 | -1 | -1.0515E-01 | 8.5972E-02 | 1.3136E-02 | 2.3625E-02 | -4.6174E-02 | 2.11E-02 |
| 7 | -1.8676 | -4.4129E-02 | -9.8688E-02 | 9.394E-02 | -4.8994E-05 | -6.8198E-02 | 5.2555E-02 |
| 8 | -6.5326 | 1.0589E-01 | -4.8937E-01 | 4.6954E-01 | -3.6505E-01 | 1.2217E-01 | -1.8399E-02 |
| 9 | 1.9599 | 8.3105E-02 | -2.0227E-01 | 1.6358E-01 | -6.8366E-02 | -1.0448E-02 | 2.0657E-02 |
| 10 | 1.8472 | -5.622E-01 | 2.854E-01 | -8.0097E-02 | -7.7121E-03 | -5.3454E-02 | 3.4221E-02 |
| 11 | -4.8893 | -2.3016E-01 | 1.1134E-01 | -3.2747E-02 | -2.5509E-02 | 1.6508E-02 | -2.4015E-03 |
| 12 | -50 | -2.7902E-02 | 5.0618E-03 | -1.3654E-02 | 1.9422E-03 | 1.2098E-03 | -2.2286E-04 |
| 13 | -90 | 1.365E-02 | 2.8433E-03 | -1.1332E-03 | -1.2545E-04 | -3.5246E-04 | 7.5869E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.52 | mm | 0.0141 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.09 | mm | 0.0327 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.38 | mm | 0.035 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.81 | mm | 0.0225 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -90.33 | mm | 0.723 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.69 | mm | 0.0295 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 11.04 | mm | 0.0883 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
