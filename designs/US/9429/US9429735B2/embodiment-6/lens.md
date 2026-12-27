# Miniature camera lens, 4 elements, 6.3 mm, f/2.08

- lens: US9429735B2/embodiment-6
- source: US9429735B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.3
- f_number: 2.08
- half_field_deg: 20.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 6.3 mm at f/2.08, with a half field of 20.2 degrees.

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
- Half field: 20.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.945 | 1.103 | 1.544 / 55.9 | element 1, asphere |
| 2 | 98.676 | -0.042 | air | asphere |
| 3 | infinity | 0.84 | air | stop |
| 4 | 51.239 | 2 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.033 | 0.49 | air | asphere |
| 6 | 7.158 | 2 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.599 | 0.27 | air | asphere |
| 8 | 3.445 | 0.635 | 1.535 / 55.7 | element 4, asphere |
| 9 | 1.167 | 1 | air | asphere |
| 10 | infinity | 0.4 | 1.517 / 64.2 |  |
| 11 | infinity | 0.901 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.6346 | 1.4715E-03 | -1.7501E-03 | 7.7926E-04 | -2.9429E-04 | 0 | 0 |
| 2 | 99 | -1.7474E-02 | 9.5181E-04 | -5.6877E-04 | -3.7096E-05 | 0 | 0 |
| 4 | 0 | -3.5253E-02 | 2.3705E-03 | -2.5739E-03 | 2.4743E-03 | -1.2041E-03 | 2.1731E-04 |
| 5 | -3.2018 | -2.4122E-02 | -1.0923E-03 | 1.5981E-03 | -4.4353E-04 | 4.6611E-05 | 2.5995E-06 |
| 6 | 1.2598 | -5.5214E-03 | -9.8415E-03 | 3.1703E-03 | -1.213E-03 | 3.5753E-04 | -3.3714E-05 |
| 7 | -1.9862 | 2.2127E-02 | -1.7334E-02 | 5.4438E-03 | -1.0907E-03 | 1.2282E-04 | -3.3257E-06 |
| 8 | -34.65 | -3.4418E-02 | -4.8108E-04 | 1.9909E-03 | -3.3684E-04 | 1.8141E-05 | 0 |
| 9 | -4.3049 | -4.8647E-02 | 9.602E-03 | -1.5029E-03 | 1.5282E-04 | -7.0055E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.52 | mm | 0.0602 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.13 | mm | 0.041 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.61 | mm | 0.0209 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.66 | mm | 0.0293 | printed | TABLE-US-00015 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.92 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.902135). The patent means something else, or the number was misread.
