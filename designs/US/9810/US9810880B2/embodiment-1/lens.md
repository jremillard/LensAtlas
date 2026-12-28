# Miniature camera lens, 6 elements, 4.08 mm, f/2.13

- lens: US9810880B2/embodiment-1
- source: US9810880B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.08
- f_number: 2.13
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.08 mm at f/2.13, with a half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.567 | 0.618 | 1.53 / 55.8 | element 1, asphere |
| 2 | -100 | 0 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | infinity | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.259 | 0.331 | air | asphere |
| 6 | 8.145 | 0.339 | 1.53 / 55.8 | element 3, asphere |
| 7 | 10.76 | 0.169 | air | asphere |
| 8 | 3.597 | 0.24 | 1.639 / 23.5 | element 4, asphere |
| 9 | 2.944 | 0.347 | air | asphere |
| 10 | 10.985 | 0.644 | 1.53 / 55.8 | element 5, asphere |
| 11 | -1.651 | 0.425 | air | asphere |
| 12 | -2.985 | 0.4 | 1.514 / 56.8 | element 6, asphere |
| 13 | 1.887 | 0.5 | air | asphere |
| 14 | infinity | 0.175 | 1.517 / 64.2 |  |
| 15 | infinity | 0.283 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.65214 | -2.9943E-02 | 1.7071E-02 | -7.215E-02 | 3.2508E-02 | 1.2836E-02 | -3.3418E-02 | 0 |
| 2 | -4.8202 | -2.9087E-02 | 2.3928E-02 | 3.9196E-02 | -1.581E-01 | 1.2721E-01 | -3.8886E-02 | 0 |
| 4 | 0 | -3.1167E-02 | 1.096E-01 | -6.0587E-02 | -1.9148E-02 | 5.1443E-02 | -1.2E-02 | 0 |
| 5 | -7.7242 | 3.7693E-02 | 1.4564E-02 | 1.1583E-01 | -1.8231E-01 | 1.5274E-01 | -2.1958E-02 | 0 |
| 6 | -47.515 | -5.7217E-02 | -2.9651E-02 | -1.5834E-01 | 2.3416E-01 | -2.6435E-01 | 1.3853E-01 | 0 |
| 7 | -1 | -1.3872E-01 | 1.6992E-01 | -3.2366E-01 | 1.4386E-01 | 1.8983E-02 | -1.863E-02 | 0 |
| 8 | -33.429 | -2.7479E-01 | 2.4672E-01 | 6.3285E-02 | -5.0131E-01 | 5.2265E-01 | -2.0945E-01 | 2.4245E-02 |
| 9 | -6.5823 | -3.1051E-01 | 2.1062E-01 | 6.7819E-02 | -3.3387E-01 | 3.3373E-01 | -1.4516E-01 | 2.3333E-02 |
| 10 | -1.0602 | -1.8342E-02 | -1.4427E-01 | 2.2131E-01 | -2.1941E-01 | 1.2721E-01 | -3.9839E-02 | 5.1074E-03 |
| 11 | -9.5568 | -1.2858E-01 | 1.2385E-01 | -1.0559E-01 | 5.8906E-02 | -1.8975E-02 | 3.4146E-03 | -2.7398E-04 |
| 12 | -35.361 | -3.7537E-01 | 3.2483E-01 | -2.0533E-01 | 8.895E-02 | -2.2591E-02 | 3.0087E-03 | -1.6283E-04 |
| 13 | -16.052 | -1.1497E-01 | 6.3847E-02 | -2.5398E-02 | 6.2878E-03 | -9.358E-04 | 7.494E-05 | -2.4296E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.08 | mm | 0.0163 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.92 | mm | 0.0234 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 60.51 | mm | 0.484 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -29.59 | mm | 0.237 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.76 | mm | 0.0221 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.19 | mm | 0.0175 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
