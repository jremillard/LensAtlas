# Miniature camera lens, 4 elements, 6.38 mm, f/2.2

- lens: US9429735B2/embodiment-7
- source: US9429735B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.38
- f_number: 2.2
- half_field_deg: 19.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 6.38 mm at f/2.2, with a half field of 19.6 degrees.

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
- Half field: 19.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.131 | air | stop |
| 2 | 3.755 | 1.504 | 1.544 / 55.9 | element 1, asphere |
| 3 | -9.509 | 0.792 | air | asphere |
| 4 | -2.981 | 1.087 | 1.639 / 23.5 | element 2, asphere |
| 5 | -86.598 | 0.609 | air | asphere |
| 6 | 9.924 | 2 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.752 | 0.29 | air | asphere |
| 8 | 5.048 | 0.662 | 1.535 / 55.7 | element 4, asphere |
| 9 | 1.255 | 1 | air | asphere |
| 10 | infinity | 0.4 | 1.517 / 64.2 |  |
| 11 | infinity | 0.902 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.178 | 2.3566E-03 | -3.0326E-03 | 1.4407E-03 | -6.0138E-04 | 0 | 0 |
| 3 | -62.896 | -1.836E-02 | -1.4075E-03 | -1.2673E-03 | 1.51E-04 | 0 | 0 |
| 4 | 0 | -1.637E-02 | -3.6153E-03 | -2.9844E-03 | 1.3225E-03 | 1.3562E-04 | -5.2672E-05 |
| 5 | -99 | -1.0029E-02 | -3.6147E-03 | 1.4576E-03 | -2.5421E-04 | 9.239E-05 | -1.3321E-05 |
| 6 | 14.435 | -4.0125E-03 | -4.4323E-03 | 1.4871E-03 | -2.4325E-04 | 4.5062E-05 | -4.2603E-06 |
| 7 | -2.2302 | 1.0023E-02 | -4.9053E-03 | 6.7198E-04 | 1.2691E-04 | -4.2941E-05 | 3.9397E-06 |
| 8 | -89.982 | -6.4756E-02 | 2.1036E-02 | -5.2259E-03 | 8.0427E-04 | -6.3336E-05 | 0 |
| 9 | -4.6463 | -4.7512E-02 | 1.4006E-02 | -3.1171E-03 | 3.7194E-04 | -1.9439E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.38 | mm | 0.0255 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.15 | mm | 0.0412 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.86 | mm | 0.0389 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.91 | mm | 0.0233 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.32 | mm | 0.0266 | printed | TABLE-US-00018 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.891142). The patent means something else, or the number was misread.
