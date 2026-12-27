# Camera lens, 4 elements, 6.25 mm, f/2.3

- lens: US9429735B2/embodiment-5
- source: US9429735B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.25
- f_number: 2.3
- half_field_deg: 19.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens system, image capturing
unit and electronic device". It has 4 elements and 6 aspheric surfaces. The focal length is 6.25 mm
at f/2.3, with a half field of 19.7 degrees.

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
- Half field: 19.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.184 | air | stop |
| 2 | 4.51 | 1.543 | 1.517 / 64.2 | element 1 |
| 3 | -14.727 | 1.054 | air |  |
| 4 | 172.223 | 2 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.477 | 0.368 | air | asphere |
| 6 | 18.687 | 2 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.529 | 0.07 | air | asphere |
| 8 | 5.055 | 0.976 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.306 | 0.6 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.1 | air |  |
| 12 | infinity | 0.4 | 1.517 / 64.2 |  |
| 13 | infinity | 0.492 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0 | -1.1409E-02 | 6.3593E-04 | -4.1892E-04 | 2.6839E-04 | -1.513E-04 | 2.9419E-05 |
| 5 | -2.8115 | -1.4574E-02 | -1.2261E-03 | 9.0124E-04 | -3.4805E-04 | 8.7702E-05 | -5.8977E-06 |
| 6 | -1 | -9.1092E-03 | -7.7863E-03 | 1.9986E-03 | 3.3046E-04 | -7.247E-05 | 1.5277E-06 |
| 7 | -3.1206 | -2.2785E-02 | 3.9095E-03 | -7.8062E-04 | 1.5454E-04 | 2.1912E-05 | -3.2868E-06 |
| 8 | -43.108 | -2.1873E-02 | -6.6779E-04 | 2.3921E-03 | -5.4072E-04 | 3.4106E-05 | 0 |
| 9 | -4.3745 | -3.746E-02 | 5.3898E-03 | -4.5282E-04 | -2.2174E-05 | 3.6455E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.25 | mm | 0.025 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.87 | mm | 0.055 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.58 | mm | 0.0446 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.69 | mm | 0.0215 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.57 | mm | 0.0286 | printed | TABLE-US-00012 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.21 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 1.6495). The patent means something else, or the number was misread.
