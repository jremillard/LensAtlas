# Miniature camera lens, 3 elements, 1.3 mm, f/2.1

- lens: US11977273B2/embodiment-9
- source: US11977273B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.3
- f_number: 2.1
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens from the patent "Optical lens system and photographing module". It has 3
elements and 6 aspheric surfaces. The focal length is 1.3 mm at f/2.1, with a half field of 38.1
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
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.058 | air | stop |
| 2 | 0.52 | 0.227 | 1.544 / 56 | element 1, asphere |
| 3 | 1.38 | 0.202 | air | asphere |
| 4 | -0.494 | 0.203 | 1.544 / 56 | element 2, asphere |
| 5 | -0.466 | 0.027 | air | asphere |
| 6 | 0.701 | 0.17 | 1.643 / 22.5 | element 3, asphere |
| 7 | 0.553 | 0.065 | air | asphere |
| 8 | infinity | 0.145 | 1.517 / 64.2 |  |
| 9 | infinity | 0.232 | air |  |
| 10 | infinity | 0.4 | 1.517 / 64.2 |  |
| 11 | infinity | 0.059 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.19206 | 1.416E+00 | -6.3755E+01 | 2.4044E+03 | -4.7476E+04 | 5.1994E+05 | -2.9397E+06 | 6.7618E+06 |
| 3 | 11.7 | -2.4424E-02 | 8.1015E+00 | -2.7674E+02 | 3.2535E+03 | -9.4937E+03 | 3.466E+04 | -7.276E+05 |
| 4 | 0.16033 | -3.697E+00 | 2.5832E+02 | -1.206E+04 | 2.9945E+05 | -4.0901E+06 | 2.9705E+07 | -8.9416E+07 |
| 5 | -0.4342 | -1.6482E+01 | 5.0237E+02 | -9.4165E+03 | 1.1481E+05 | -8.5777E+05 | 3.6123E+06 | -6.4537E+06 |
| 6 | -44.286 | -8.0384E+00 | 1.2245E+02 | -1.3668E+03 | 9.7879E+03 | -4.3362E+04 | 1.0454E+05 | -1.0257E+05 |
| 7 | -4.3572 | -7.2572E+00 | 6.5552E+01 | -4.2117E+02 | 1.7034E+03 | -4.165E+03 | 5.4785E+03 | -2.9413E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.3 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.4 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.23 | mm | 0.0338 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.42 | mm | 0.0594 | printed | TABLE-US-00024 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 0.86 | mm | 0.006 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.895122). The patent means something else, or the number was misread.
