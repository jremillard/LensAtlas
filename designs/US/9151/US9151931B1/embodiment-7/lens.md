# Miniature camera lens, 5 elements, 3.97 mm, f/2.25

- lens: US9151931B1/embodiment-7
- source: US9151931B1
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.97
- f_number: 2.25
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 3.97 mm at f/2.25, with a half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.276 | air | stop |
| 2 | 1.649 | 0.46 | 1.544 / 55.9 | element 1, asphere |
| 3 | 47.057 | 0.246 | air | asphere |
| 4 | -100 | 0.207 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.781 | 0.269 | air | asphere |
| 6 | 20.598 | 1.319 | 1.544 / 55.9 | element 3, asphere |
| 7 | -8.849 | 0.257 | air | asphere |
| 8 | 1.93 | 0.421 | 1.544 / 55.9 | element 4, asphere |
| 9 | 19.95 | 0.633 | air | asphere |
| 10 | -2.275 | 0.35 | 1.535 / 55.7 | element 5, asphere |
| 11 | 3.897 | 0.315 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.274 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.43736 | -6.3412E-03 | 9.454E-02 | -3.3261E-01 | 7.3947E-01 | -8.8369E-01 | 5.6974E-01 | -1.4886E-01 |
| 3 | 89.775 | 2.289E-02 | -1.6455E-02 | 1.0292E-01 | -1.2914E-01 | -2.1946E-02 | 1.5519E-01 | -8.8257E-02 |
| 4 | -1 | -6.0383E-02 | 8.6433E-02 | -5.108E-02 | -1.2521E-01 | -1.1528E-02 | 2.8603E-01 | -2.2465E-01 |
| 5 | -2.2375 | -3.9894E-02 | 1.3E-01 | -8.2287E-02 | -3.8064E-02 | 6.4062E-02 | -1.2977E-02 | 3.8592E-03 |
| 6 | -35.36 | -7.7502E-02 | 9.3752E-02 | -2.4226E-01 | 4.0029E-01 | -4.0597E-01 | 2.111E-01 | -4.1689E-02 |
| 7 | 16.571 | -2.455E-01 | 1.5167E-01 | -7.7398E-02 | 8.8838E-03 | 1.6974E-02 | -1.0644E-02 | 1.9803E-03 |
| 8 | -6.6261 | -7.5921E-02 | 5.1264E-02 | -9.2446E-02 | 6.3647E-02 | -2.8994E-02 | 7.6737E-03 | -7.9009E-04 |
| 9 | 45.341 | 6.3285E-02 | -2.1952E-02 | -2.3263E-02 | 1.9042E-02 | -5.6827E-03 | 7.8574E-04 | -4.1968E-05 |
| 10 | -0.2137 | -6.2972E-02 | 5.2867E-02 | 3.1575E-03 | -7.7797E-03 | 2.1882E-03 | -2.6225E-04 | 1.2078E-05 |
| 11 | -0.30642 | -9.944E-02 | 3.9455E-02 | -1.0843E-02 | 9.8141E-04 | 1.6033E-04 | -3.668E-05 | 1.8701E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.97 | mm | 0.0159 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.13 | mm | 0.025 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.23 | mm | 0.0338 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.56 | mm | 0.0925 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.89 | mm | 0.0311 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.63 | mm | 0.021 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
