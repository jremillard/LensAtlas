# Miniature camera lens, 4 elements, 3.85 mm, f/2

- lens: US9667847B2/embodiment-7
- source: US9667847B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.85
- f_number: 2
- half_field_deg: 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging device and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 3.85 mm at f/2, with a half field of 17.5 degrees.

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
- Half field: 17.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.445 | air | stop |
| 2 | 1.205 | 0.877 | 1.507 / 56.8 | element 1, asphere |
| 3 | -5.55 | 0.069 | air | asphere |
| 4 | 3.065 | 0.271 | 1.615 / 23.4 | element 2, asphere |
| 5 | 1.013 | 0.934 | air | asphere |
| 6 | -11.641 | 0.372 | 1.615 / 23.4 | element 3, asphere |
| 7 | -1.66 | 0.103 | air | asphere |
| 8 | -1.377 | 0.28 | 1.507 / 56.8 | element 4, asphere |
| 9 | -32.019 | 0.3 | air | asphere |
| 10 | infinity | 0.145 | 1.51 / 64.2 |  |
| 11 | infinity | 0.509 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.5167 | 1.62E-01 | 2.0106E-02 | -1.5659E-01 | 3.1322E-01 | -2.524E-01 | 7.8877E-02 |
| 3 | -22.348 | 2.3265E-02 | 2.01E-01 | -6.5813E-01 | 1.1279E+00 | -1.0198E+00 | 3.6369E-01 |
| 4 | -46.627 | -8.9051E-02 | 2.6032E-01 | -4.5243E-01 | 3.9884E-01 | -2.0985E-03 | -2.1207E-01 |
| 5 | -1.8677 | -1.3686E-01 | 3.5708E-01 | 1.6225E+00 | -8.2526E+00 | 1.6497E+01 | -1.1198E+01 |
| 6 | 49.572 | -2.5274E-01 | 7.2733E-01 | -3.8339E+00 | 9.3446E+00 | -1.3101E+01 | 7.2815E+00 |
| 7 | 1.3239 | -1.1038E-01 | 1.284E+00 | -5.1768E+00 | 1.0467E+01 | -1.0463E+01 | 4.0852E+00 |
| 8 | 0.72677 | -7.2818E-02 | 8.8289E-01 | -3.519E+00 | 7.5895E+00 | -7.2937E+00 | 2.5757E+00 |
| 9 | 49.609 | -1.6896E-01 | -1.038E-01 | 3.2898E-01 | -4.2827E-01 | 2.9504E-01 | -9.1568E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.85 | mm | 0.0154 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.04 | mm | 0.0163 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.59 | mm | 0.0207 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.1 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.85 | mm | 0.0228 | printed | TABLE-US-00018 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.03 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.938461). The patent means something else, or the number was misread.
