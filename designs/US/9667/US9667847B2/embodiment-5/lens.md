# Miniature camera lens, 4 elements, 4.63 mm, f/2.45

- lens: US9667847B2/embodiment-5
- source: US9667847B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.63
- f_number: 2.45
- half_field_deg: 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging device and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 4.63 mm at f/2.45, with a half field of 14.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.216 | 0.818 | 1.528 / 55.7 | element 1, asphere |
| 2 | -2.647 | -0.094 | air | asphere |
| 3 | infinity | 0.144 | air | stop |
| 4 | -4.187 | 0.23 | 1.621 / 23.5 | element 2, asphere |
| 5 | 1.95 | 1.564 | air | asphere |
| 6 | -2 | 0.25 | 1.621 / 23.5 | element 3, asphere |
| 7 | -1.614 | 0.169 | air | asphere |
| 8 | -1.168 | 0.303 | 1.537 / 55.9 | element 4, asphere |
| 9 | -2.826 | 0.3 | air | asphere |
| 10 | infinity | 0.21 | 1.51 / 64.2 |  |
| 11 | infinity | 0.289 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.5527 | 1.569E-01 | -1.9574E-03 | -1.2157E-01 | 2.3247E-01 | -1.9964E-01 | 2.1385E-02 |
| 2 | -9.4519 | -3.2202E-02 | 4.1278E-01 | -1.242E+00 | 1.7345E+00 | -1.2743E+00 | 3.7837E-01 |
| 4 | -16.221 | -5.3186E-02 | 6.057E-01 | -1.2281E+00 | 7.961E-01 | 6.9729E-01 | -7.6602E-01 |
| 5 | 1.1588 | 3.3235E-02 | -3.3824E-02 | 2.8216E+00 | -1.16E+01 | 2.1676E+01 | -1.4256E+01 |
| 6 | 0.1233 | -3.4617E-01 | -1.4592E-01 | 2.0264E+00 | -9.3153E+00 | 1.378E+01 | -6.2103E+00 |
| 7 | -18.503 | -2.6799E-01 | 1.4534E+00 | -4.8753E+00 | 6.5188E+00 | -4.1532E+00 | 1.1507E+00 |
| 8 | 0.015259 | 1.3123E+00 | -1.603E+00 | 5.0132E-01 | 8.1525E-01 | -8.5878E-01 | 2.7569E-01 |
| 9 | -1.1926 | 4.6841E-01 | -7.4439E-01 | 5.383E-01 | -2.1704E-01 | 4.2334E-02 | -2.6762E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.7 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.11 | mm | 0.0169 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.78 | mm | 0.0862 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.96 | mm | 0.0317 | printed | TABLE-US-00012 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 2.15 | mm | 0.0086 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.742906). The patent means something else, or the number was misread.
