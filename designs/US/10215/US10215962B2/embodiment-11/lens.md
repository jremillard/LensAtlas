# Wide-angle lens, 6 elements, 1.52 mm, f/2.3

- lens: US10215962B2/embodiment-11
- source: US10215962B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.52
- f_number: 2.3
- half_field_deg: 84
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 6 elements and 10 aspheric surfaces. The focal length
is 1.52 mm at f/2.3, with a half field of 84 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 84.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.849 | 1.6 | 1.717 / 48 | element 1 |
| 2 | 1.305 | 1.207 | air |  |
| 3 | -3.269 | 0.987 | 1.741 / 27.8 | element 2, asphere |
| 4 | -1.831 | 0.134 | air | asphere |
| 5 | -2.519 | 1.465 | 1.697 / 48.5 | element 3, asphere |
| 6 | -2.081 | -0.123 | air | asphere |
| 7 | infinity | 0.586 | air | stop |
| 8 | 4.848 | 1.422 | 1.518 / 59 | element 4, asphere |
| 9 | -1.636 | 0.035 | air | asphere |
| 10 | -1.229 | 0.58 | 1.741 / 27.8 | element 5, asphere |
| 11 | 188.286 | 0.085 | air | asphere |
| 12 | 2.594 | 2.372 | 1.487 / 70.4 | element 6, asphere |
| 13 | -1.835 | 0.774 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.923 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 4.4732 | 2.6187E-02 | -2.2848E-02 | 3.1319E-02 | -2.3627E-02 | 1.1951E-02 | -2.3561E-03 | 0 |
| 4 | -6.225 | 7.5413E-02 | -1.3858E-01 | 2.51E-01 | -2.2611E-01 | 1.1733E-01 | -1.6108E-02 | 0 |
| 5 | -31.408 | -3.9462E-03 | 9.9699E-02 | -9.325E-02 | 8.3504E-02 | -2.295E-02 | 0 | 0 |
| 6 | -10.893 | -1.2912E-01 | 1.3101E-01 | -1.2304E-01 | 7.3984E-02 | -1.2634E-02 | 0 | 0 |
| 8 | -90 | 8.6487E-02 | -1.4735E-01 | 1.5569E-01 | -1.0679E-01 | 2.9561E-02 | 0 | 0 |
| 9 | -0.26965 | -3.8304E-01 | 7.4371E-01 | -6.9795E-01 | 3.4613E-01 | -8.9659E-02 | 1.0127E-02 | 0 |
| 10 | -1.3412 | -1.0819E-01 | 3.1007E-01 | -2.8352E-01 | 1.0135E-01 | -8.7764E-03 | -1.1213E-03 | 0 |
| 11 | -90 | 1.2539E-01 | -1.1272E-01 | 7.4402E-02 | -3.3581E-02 | 9.3933E-03 | -1.4594E-03 | 9.5902E-05 |
| 12 | -8.9533 | 7.5928E-03 | -1.9681E-03 | 2.5307E-03 | -1.1616E-03 | 2.7952E-04 | -3.628E-05 | 1.966E-06 |
| 13 | -3.9793 | -3.9003E-02 | 1.5563E-02 | -2.5701E-03 | -2.2561E-04 | 2.1584E-04 | -3.7361E-05 | 2.0433E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.52 | mm | 0.00608 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.22 | mm | 0.0178 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.35 | mm | 0.0348 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.23 | mm | 0.0578 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.55 | mm | 0.0204 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.65 | mm | 0.0132 | printed | TABLE-US-00030 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.67 | mm | 0.0214 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
