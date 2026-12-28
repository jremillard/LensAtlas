# Miniature camera lens, 6 elements, 4.04 mm, f/2.35

- lens: US9195030B2/embodiment-7
- source: US9195030B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.04
- f_number: 2.35
- half_field_deg: 39.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly,
imaging device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal length is
4.04 mm at f/2.35, with a half field of 39.7 degrees.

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
- Half field: 39.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.638 | 0.352 | 1.542 / 62.9 | element 1, asphere |
| 2 | 1.481 | 0.2 | air | asphere |
| 3 | infinity | -0.066 | air | stop |
| 4 | 1.48 | 0.41 | 1.544 / 55.9 | element 2, asphere |
| 5 | 4.094 | 0.172 | air | asphere |
| 6 | infinity | 0.4 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.673 | 0.126 | air | asphere |
| 8 | -1.269 | 0.74 | 1.639 / 23.5 | element 4, asphere |
| 9 | -3.374 | 0.172 | air | asphere |
| 10 | 2.047 | 0.555 | 1.544 / 55.9 | element 5, asphere |
| 11 | 10.604 | 0.775 | air | asphere |
| 12 | 14.796 | 0.386 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.953 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.312 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.93204 | -5.9141E-02 | -3.3653E-02 | 2.9295E-01 | -6.9881E-01 | 7.297E-01 | -3.0317E-01 | 0 |
| 2 | -0.62675 | -2.0688E-01 | 1.4799E-01 | 3.3886E-02 | -3.2429E-01 | 3.3761E-01 | -2.0969E-01 | 0 |
| 4 | -5.6314 | -2.9545E-02 | 2.8388E-03 | -5.3913E-01 | 1.284E+00 | -1.6469E+00 | 7.2561E-01 | 0 |
| 5 | -18.411 | -8.8579E-02 | -1.9014E-01 | 6.5909E-02 | -1.4636E-01 | 2.237E-01 | -4.9512E-03 | 0 |
| 6 | -1 | -1.4247E-01 | -6.393E-02 | -2.9749E-01 | 2.7538E-01 | 3.5397E-01 | -2.7736E-01 | 0 |
| 7 | -8.2366 | -8.9235E-02 | -1.2475E-01 | 1.5778E-01 | -2.5382E-02 | -5.3508E-02 | 3.6011E-02 | 0 |
| 8 | -1.0487 | 1.1575E-01 | -2.1046E-01 | 5.9242E-01 | -8.058E-01 | 5.37E-01 | -1.3524E-01 | 0 |
| 9 | -2.1803 | -8.47E-02 | 1.7099E-01 | -1.3293E-01 | 7.5439E-02 | -2.3177E-02 | 2.6689E-03 | 0 |
| 10 | -14.448 | 2.1864E-02 | -1.6164E-02 | -9.3716E-04 | 3.4849E-03 | -1.1943E-03 | 1.4738E-04 | -5.2919E-06 |
| 11 | -2.9181 | 2.8569E-02 | -1.336E-02 | -7.0042E-03 | 6.7956E-03 | -2.0434E-03 | 2.7438E-04 | -1.4069E-05 |
| 12 | 20.834 | -1.7755E-01 | 1.1422E-01 | -5.8412E-02 | 1.9302E-02 | -3.5779E-03 | 3.4131E-04 | -1.3129E-05 |
| 13 | -9.3688 | -8.4873E-02 | 4.2568E-02 | -1.767E-02 | 4.6269E-03 | -7.1008E-04 | 5.8214E-05 | -1.9588E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.04 | mm | 0.0162 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -133.13 | mm | 1.07 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.04 | mm | 0.0323 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.91 | mm | 0.0393 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.69 | mm | 0.0295 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.56 | mm | 0.0365 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.25 | mm | 0.034 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element1` (calculated -134.509): very weak element, printed radii too coarse
  (-134.5 from the table against printed -133.13).
