# Miniature camera lens, 6 elements, 4.37 mm, f/2.7

- lens: US9417434B1/embodiment-6
- source: US9417434B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.37
- f_number: 2.7
- half_field_deg: 24.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.37 mm at f/2.7, with a half field of 24.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.573 | 0.51 | 1.544 / 55.9 | element 1, asphere |
| 2 | 4.961 | 0.03 | air | asphere |
| 3 | 5.127 | 0.23 | 1.639 / 23.5 | element 2, asphere |
| 4 | 2.47 | 0.127 | air | asphere |
| 5 | infinity | 0.041 | air | stop |
| 6 | 1.941 | 0.668 | 1.544 / 55.9 | element 3, asphere |
| 7 | 12.086 | 0.539 | air | asphere |
| 8 | -2.115 | 0.7 | 1.608 / 25.7 | element 4, asphere |
| 9 | -1.834 | 0.368 | air | asphere |
| 10 | -1.041 | 0.561 | 1.608 / 25.7 | element 5, asphere |
| 11 | -2.507 | 0.05 | air | asphere |
| 12 | -4.817 | 0.419 | 1.544 / 55.9 | element 6, asphere |
| 13 | -3.439 | 0.2 | air | asphere |
| 14 | infinity | 0.248 | 1.517 / 64.2 |  |
| 15 | infinity | 0.13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.14634 | -3.161E-02 | -3.905E-02 | 3.1698E-02 | -8.1256E-02 | 6.9967E-02 | -2.206E-02 |
| 2 | -1 | -1.3135E-01 | 1.4198E-01 | -5.6833E-02 | -1.4515E-01 | 2.0165E-01 | -8.0374E-02 |
| 3 | 22.832 | -1.6035E-01 | 3.1479E-01 | -2.855E-01 | 1.5864E-03 | 1.6306E-01 | -9.4883E-02 |
| 4 | -16.308 | -1.3683E-02 | 2.2372E-01 | -2.4481E-01 | 1.9155E-01 | -8.6685E-02 | 9.3997E-02 |
| 6 | -1 | -1.0388E-01 | 1.7379E-01 | -4.0726E-02 | -8.769E-03 | 1.604E-01 | -3.9718E-02 |
| 7 | -36.307 | -8.1309E-02 | -5.3452E-02 | 5.7565E-02 | -7.5913E-03 | -8.9785E-02 | 2.3693E-01 |
| 8 | -1 | -2.039E-01 | -2.6803E-01 | 2.1736E-01 | -8.8536E-01 | 5.712E-01 | 1.2069E-01 |
| 9 | 1.1629 | 1.0969E-01 | -1.488E-01 | 1.2421E-01 | -6.8616E-02 | -2.0852E-02 | 4.4717E-02 |
| 10 | -3.6484 | -7.1177E-02 | -5.2949E-02 | 2.1935E-02 | -7.8718E-04 | -8.2123E-02 | 5.5724E-02 |
| 11 | -6.8036 | -1.4754E-01 | 7.5384E-02 | -1.2064E-03 | -2.9452E-02 | 1.5257E-02 | -2.5558E-03 |
| 12 | 5.2999 | -4.3844E-02 | 4.4463E-02 | -9.2652E-03 | -3.9089E-04 | 1.9819E-04 | -5.9321E-06 |
| 13 | -90 | 8.2335E-02 | -6.6513E-02 | 2.0938E-02 | -1.7204E-03 | -4.8085E-04 | 7.925E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.37 | mm | 0.0175 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.02 | mm | 0.0322 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.72 | mm | 0.0618 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.15 | mm | 0.0332 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.7 | mm | 0.0936 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.42 | mm | 0.0274 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 19.95 | mm | 0.16 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
