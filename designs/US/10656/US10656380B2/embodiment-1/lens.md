# Wide-angle lens, 7 elements, 1.91 mm, f/2.15

- lens: US10656380B2/embodiment-1
- source: US10656380B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.91
- f_number: 2.15
- half_field_deg: 59
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 1.91 mm at f/2.15, with a half field of 59 degrees.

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
- Half field: 59.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.691 | 0.218 | 2.144 / 17.8 | element 1, asphere |
| 2 | -2.305 | 0.016 | air | asphere |
| 3 | infinity | 0.044 | air | stop |
| 4 | 308.78 | 0.267 | 1.544 / 55.9 | element 2, asphere |
| 5 | 28.365 | 0.061 | air | asphere |
| 6 | 2.876 | 0.346 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.186 | 0.111 | air | asphere |
| 8 | -4.248 | 0.2 | 1.669 / 19.5 | element 4, asphere |
| 9 | 5.79 | 0.126 | air | asphere |
| 10 | -1.742 | 0.844 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.656 | 0.035 | air | asphere |
| 12 | 2.798 | 0.25 | 1.669 / 19.5 | element 6, asphere |
| 13 | 1.383 | 0.037 | air | asphere |
| 14 | 0.671 | 0.25 | 1.544 / 55.9 | element 7, asphere |
| 15 | 0.515 | 0.7 | air | asphere |
| 16 | infinity | 0.11 | 1.517 / 64.2 |  |
| 17 | infinity | 0.286 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.4448 | -2.3636E-02 | -1.8841E-02 | 2.2536E-01 | -1.4957E-01 | 0 | 0 | 0 |
| 2 | -8.0405 | -4.7006E-02 | 8.7654E-02 | -2.9638E-02 | 9.8025E-02 | 0 | 0 | 0 |
| 4 | -90 | -2.5668E-01 | 2.7268E-01 | -2.2951E+00 | -3.7977E+00 | 0 | 0 | 0 |
| 5 | 20 | -1.0193E+00 | -8.7515E-01 | 2.0434E+00 | -4.4659E+00 | 0 | 0 | 0 |
| 6 | -21.418 | -4.4016E-01 | -1.2339E+00 | 7.494E-01 | -3.932E+00 | 7.8012E+00 | 0 | 0 |
| 7 | -42.009 | -1.4138E-01 | 3.1113E-01 | -1.8077E+00 | 1.9438E+00 | -1.2493E+00 | 0 | 0 |
| 8 | 10.558 | -9.5529E-01 | 1.4373E+00 | -1.4897E+00 | 1.274E+00 | -1.055E+00 | 4.662E-01 | 0 |
| 9 | -35.117 | -7.3912E-01 | 1.5783E+00 | -2.2541E+00 | 2.1406E+00 | -1.2093E+00 | 3.1084E-01 | -2.0218E-02 |
| 10 | -14.745 | -3.6296E-01 | 1.0847E+00 | -1.2539E+00 | 7.5463E-01 | -2.2478E-01 | 2.4886E-02 | 0 |
| 11 | -1.9189 | -1.1895E-01 | -9.0242E-02 | 3.1575E-01 | -6.0334E-01 | 6.5194E-01 | -2.9335E-01 | 4.4743E-02 |
| 12 | -68.796 | 3.9817E-01 | -5.3918E-01 | 3.4973E-01 | -1.2636E-01 | 2.3733E-02 | -1.9241E-03 | 2.9235E-05 |
| 13 | -3.5719 | 1.8517E-01 | -3.2718E-01 | 2.2479E-01 | -8.5932E-02 | 1.8484E-02 | -2.0801E-03 | 9.5006E-05 |
| 14 | -1.9269 | -3.1011E-01 | 2.8735E-01 | -1.7575E-01 | 5.8107E-02 | -1.0207E-02 | 9.0122E-04 | -3.1449E-05 |
| 15 | -2.9538 | -1.7219E-01 | 1.3242E-01 | -6.6951E-02 | 1.8025E-02 | -2.5533E-03 | 1.7769E-04 | -4.7505E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.91 | mm | 0.00764 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.8 | mm | 0.0864 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -57.47 | mm | 0.46 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.84 | mm | 0.0227 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.63 | mm | 0.029 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.52 | mm | 0.0122 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -9.34 | mm | 0.0747 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
