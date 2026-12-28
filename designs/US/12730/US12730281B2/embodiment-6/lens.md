# Camera lens, 4 elements, 14.77 mm, f/2.73

- lens: US12730281B2/embodiment-6
- source: US12730281B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.77
- f_number: 2.73
- half_field_deg: 15.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing system lens assembly,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 14.77 mm at f/2.73, with a half field of 15.9 degrees.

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
- Half field: 15.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.597 | air | stop |
| 2 | 5.6772 | 1.327 | 1.562 / 44.6 | element 1, asphere |
| 3 | -4.2998 | 0.112 | air | asphere |
| 4 | -9.8 | 0.35 | 1.614 / 25.6 | element 2, asphere |
| 5 | -12 | 0.2 | air | asphere |
| 6 | 3.9964 | 0.3 | 1.587 / 28.3 | element 3, asphere |
| 7 | 1.6173 | 0.745 | air | asphere |
| 8 | -5.223 | 0.466 | 1.534 / 56 | element 4, asphere |
| 9 | -4.3778 | 0.034 | air | asphere |
| 10 | infinity | 0.3 | air |  |
| 11 | infinity | 14.3 | 1.545 / 56.1 |  |
| 12 | infinity | 0.1 | air |  |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.814 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.3827 | 2.0082119E-03 | -1.946075E-03 | 1.434024E-03 | -7.6288589E-04 | 2.5215178E-04 | -5.0411575E-05 | 5.9898681E-06 |
| 3 | -4.36059 | 6.0471695E-03 | 2.2312871E-02 | -1.8509935E-02 | 7.4521011E-03 | -1.8078057E-03 | 2.7582579E-04 | -2.5901724E-05 |
| 4 | -37.0318 | -2.459027E-02 | 8.156909E-02 | -6.8874252E-02 | 4.3306213E-02 | -2.1048315E-02 | 7.5220799E-03 | -1.8992196E-03 |
| 5 | 0 | 3.2112217E-02 | -1.1089874E-02 | 1.8740521E-02 | -6.8995953E-03 | -2.7821245E-04 | 5.4387791E-04 | 1.5619776E-05 |
| 6 | 0 | 5.5837291E-02 | -1.8522208E-01 | 2.0880377E-01 | -1.3475995E-01 | 5.5604679E-02 | -1.5812815E-02 | 3.2992365E-03 |
| 7 | -3.77463 | 9.0660318E-02 | -1.9842279E-01 | 2.2226993E-01 | -1.4799668E-01 | 6.1060733E-02 | -1.5913658E-02 | 2.563324E-03 |
| 8 | 0 | 3.3195545E-02 | -1.014756E-02 | -2.0890235E-03 | 1.2719413E-02 | -1.046148E-02 | 4.1210891E-03 | -8.7922033E-04 |
| 9 | -17.7127 | -9.5244035E-03 | 7.8661246E-03 | -7.0598788E-03 | 8.5281534E-03 | -5.8575218E-03 | 2.3238229E-03 | -5.2444147E-04 |

| surface | A18 | A20 | A22 | A24 |
|---|---|---|---|---|
| 2 | -3.912347E-07 | 1.0882761E-08 | 0 | 0 |
| 3 | 1.3663343E-06 | -3.085843E-08 | 0 | 0 |
| 4 | 3.2592822E-04 | -3.5990938E-05 | 2.3027001E-06 | -6.4862202E-08 |
| 5 | -6.7796882E-05 | 1.789145E-05 | -1.9368124E-06 | 7.8028672E-08 |
| 6 | -5.2250637E-04 | 6.0405581E-05 | -4.4159463E-06 | 1.4742256E-07 |
| 7 | -2.3293701E-04 | 9.1005829E-06 | 0 | 0 |
| 8 | 9.853597E-05 | -4.5984488E-06 | 0 | 0 |
| 9 | 6.2594603E-05 | -3.0855279E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.77 | mm | 0.0591 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.57 | mm | 0.0366 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -92.72 | mm | 0.742 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.85 | mm | 0.0388 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 42.48 | mm | 0.34 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
