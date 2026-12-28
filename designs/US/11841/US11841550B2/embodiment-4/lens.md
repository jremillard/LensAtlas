# Miniature camera lens, 6 elements, 3.79 mm, f/2.44

- lens: US11841550B2/embodiment-4
- source: US11841550B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.79
- f_number: 2.44
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.79 mm at f/2.44, with a half field of 30.5 degrees.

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
- Half field: 30.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.18 | air | stop |
| 2 | -1.584 | 0.253 | 1.669 / 19.5 | element 1, asphere |
| 3 | -1.847 | 0.03 | air | asphere |
| 4 | -22.127 | 0.778 | 1.544 / 56 | element 2, asphere |
| 5 | -2.163 | 0.035 | air | asphere |
| 6 | infinity | 3 | 1.517 / 64.2 |  |
| 7 | infinity | 0.064 | air |  |
| 8 | -10.892 | 0.22 | 1.679 / 18.4 | element 3, asphere |
| 9 | 6.199 | 0.258 | air | asphere |
| 10 | 74.913 | 1.215 | 1.544 / 56 | element 4, asphere |
| 11 | -2.023 | 0.035 | air | asphere |
| 12 | 3.973 | 0.313 | 1.529 / 45.4 | element 5, asphere |
| 13 | 1.27 | 0.061 | air | asphere |
| 14 | 0.736 | 0.46 | 1.534 / 55.9 | element 6, asphere |
| 15 | 0.885 | 0.7 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.242 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.9519 | 5.1286E-02 | -3.1593E-01 | 1.2101E+00 | -2.5598E+00 | 2.8468E+00 | -1.2798E+00 | 0 |
| 3 | -3.0012 | 1.3745E-03 | 1.5514E-01 | -7.3936E-01 | 1.6908E+00 | -1.7894E+00 | 7.2171E-01 | 0 |
| 4 | -15.219 | -6.3653E-02 | 2.6133E-02 | -2.3064E-01 | 5.939E-01 | -6.5805E-01 | 2.545E-01 | 0 |
| 5 | 1.6045 | -2.4797E-02 | 6.6045E-02 | -1.3514E-01 | 1.5752E-01 | -9.2039E-02 | 2.0768E-02 | 0 |
| 8 | -48.609 | -1.4153E-02 | 3.1479E-02 | -9.9201E-03 | 6.5648E-04 | 2.2144E-04 | -3.3685E-05 | 0 |
| 9 | 2.8452 | -3.2152E-03 | -7.7501E-03 | 2.0343E-02 | -1.0615E-02 | 2.3251E-03 | -1.9337E-04 | 0 |
| 10 | -1 | 4.9945E-02 | -7.0754E-02 | 5.0332E-02 | -1.7245E-02 | 2.9729E-03 | -2.0683E-04 | 0 |
| 11 | -1.1613 | 2.3338E-02 | -2.8593E-02 | 1.7636E-02 | -4.5296E-03 | 5.2989E-04 | -1.7893E-05 | 0 |
| 12 | -7.7949 | 1.1192E-01 | -1.2254E-01 | 6.9018E-02 | -2.2146E-02 | 3.7546E-03 | -2.6874E-04 | 0 |
| 13 | -8.8069 | 7.1281E-02 | -4.756E-02 | 1.0366E-02 | 9.2117E-04 | -8.2449E-04 | 9.2741E-05 | 0 |
| 14 | -2.771 | 4.116E-02 | -8.9831E-02 | 1.4061E-02 | 1.3561E-02 | -6.6767E-03 | 1.1388E-03 | -6.8335E-05 |
| 15 | -1.9901 | 5.0659E-02 | -1.566E-01 | 9.4882E-02 | -2.9465E-02 | 5.1171E-03 | -4.6861E-04 | 1.747E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.79 | mm | 0.0152 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -26.93 | mm | 0.215 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.35 | mm | 0.0348 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.79 | mm | 0.0463 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.64 | mm | 0.0291 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.67 | mm | 0.0294 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.94 | mm | 0.0315 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
