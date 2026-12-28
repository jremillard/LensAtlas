# Miniature camera lens, 4 elements, 5.39 mm, f/2.4

- lens: US10295789B2/embodiment-3
- source: US10295789B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.39
- f_number: 2.4
- half_field_deg: 22.85
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Four-piece optical lens
system". It has 4 elements and 8 aspheric surfaces. The focal length is 5.39 mm at f/2.4, with a
half field of 22.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.419 | air |  |
| 2 | infinity | -0.419 | air | stop |
| 3 | 1.568 | 1.063 | 1.535 / 55.6 | element 1, asphere |
| 4 | -68.557 | 0.111 | air | asphere |
| 5 | 86.844 | 0.356 | 1.65 / 21.4 | element 2, asphere |
| 6 | 2.741 | 1.39 | air | asphere |
| 7 | -14.829 | 0.631 | 1.65 / 21.4 | element 3, asphere |
| 8 | -3.676 | 0.322 | air | asphere |
| 9 | -2.282 | 0.301 | 1.535 / 55.6 | element 4, asphere |
| 10 | -43.042 | 0.463 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.425 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -1.3224 | 4.0791E-02 | 5.3619E-03 | 4.4121E-04 | 1.6593E-03 | -1.197E-04 | -8.184E-05 |
| 4 | -500 | 5.8211E-03 | 3.5265E-03 | -1.0191E-02 | 9.5285E-03 | -1.9003E-03 | -3.3649E-03 |
| 5 | -497.55 | 2.6106E-03 | 1.3653E-02 | -2.2613E-02 | 6.2832E-03 | 1.4214E-02 | -1.3476E-02 |
| 6 | 1.836 | 3.6775E-02 | 1.3407E-02 | 3.5198E-02 | -3.0582E-02 | 2.4346E-02 | 1.101E-02 |
| 7 | 90.345 | -5.6224E-02 | 2.9983E-02 | -9.3283E-02 | 6.0398E-02 | -2.4896E-02 | 2.3473E-03 |
| 8 | 4.16 | -1.254E-02 | 4.3167E-02 | -8.522E-02 | 5.2475E-02 | -1.5864E-02 | 2.0125E-03 |
| 9 | 0.46533 | -1.7686E-02 | 4.8501E-02 | -5.8019E-02 | 3.8589E-02 | -1.1114E-02 | 1.1872E-03 |
| 10 | -500 | -5.2063E-02 | 4.5208E-04 | 7.4355E-03 | -2.5765E-03 | 2.7716E-04 | -5.0949E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.39 | mm | 0.0216 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.87 | mm | 0.023 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.32 | mm | 0.0346 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.29 | mm | 0.0583 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element2` (calculated -4.36163), `f_element3` (calculated 7.35545): printed
  element focal length is about 1% short of the value from the table's index (V=21.4 element,
  probably another wavelength or rounded index).
