# Miniature camera lens, 3 elements, 1.2 mm, f/2.1

- lens: US11977273B2/embodiment-4
- source: US11977273B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.2
- f_number: 2.1
- half_field_deg: 39.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens from the patent "Optical lens system and photographing module". It has 3
elements and 6 aspheric surfaces. The focal length is 1.2 mm at f/2.1, with a half field of 39.35
degrees.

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
- Half field: 39.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.038 | air | stop |
| 2 | 0.721 | 0.285 | 1.544 / 56 | element 1, asphere |
| 3 | -2.109 | 0.165 | air | asphere |
| 4 | -0.331 | 0.187 | 1.544 / 56 | element 2, asphere |
| 5 | -0.329 | 0.079 | air | asphere |
| 6 | 1.401 | 0.195 | 1.544 / 56 | element 3, asphere |
| 7 | 0.598 | 0.084 | air | asphere |
| 8 | infinity | 0.145 | 1.517 / 64.2 |  |
| 9 | infinity | 0.13 | air |  |
| 10 | infinity | 0.4 | 1.517 / 64.2 |  |
| 11 | infinity | 0.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -7.3681 | 5.203E-02 | 3.4565E+01 | -5.8406E+02 | -1.1821E+03 | 2.491E+04 | 5.5585E+05 | -5.228E+06 |
| 3 | 24.58 | -1.8664E+00 | -1.8272E+01 | 9.3994E+01 | 6.6402E+02 | -1.9859E+03 | -4.869E+04 | 8.3694E+04 |
| 4 | -0.97884 | -5.9509E-01 | 2.0953E+01 | 5.87E+02 | -3.6009E+03 | -6.957E+03 | 2.2021E+04 | 1.4661E+05 |
| 5 | -3.6797 | -4.7926E+00 | 5.105E+01 | 9.7087E+01 | 3.5696E+01 | -5.4133E+03 | -1.148E+04 | 9.1373E+04 |
| 6 | 2.7071 | -2.6972E+00 | 8.7477E+00 | -2.2301E+01 | -2.3357E+01 | 3.0097E+02 | -6.962E+02 | 5.5261E+02 |
| 7 | -10.466 | -1.4048E+00 | 2.9759E+00 | -4.4865E+00 | -2.917E+00 | 7.163E+00 | 1.2846E+01 | -2.6628E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.02 | mm | 0.00816 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.95 | mm | 0.0236 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.09 | mm | 0.0167 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.12 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.764258). The patent means something else, or the number was misread.
