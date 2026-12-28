# Miniature camera lens, 6 elements, 3.75 mm, f/2.22

- lens: US9405100B2/embodiment-8
- source: US9405100B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.75
- f_number: 2.22
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.75 mm at f/2.22, with a
half field of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.23 | air | stop |
| 2 | 1.634 | 0.422 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.993 | 0.133 | air | asphere |
| 4 | 2.74 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.646 | 0.23 | air | asphere |
| 6 | 14.616 | 0.25 | 1.544 / 55.9 | element 3, asphere |
| 7 | -86.443 | 0.156 | air | asphere |
| 8 | 100 | 0.312 | 1.544 / 55.9 | element 4, asphere |
| 9 | -3.424 | 0.391 | air | asphere |
| 10 | -0.788 | 0.28 | 1.64 / 23.3 | element 5, asphere |
| 11 | -1.036 | 0.123 | air | asphere |
| 12 | 2.018 | 1.116 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.636 | 0.7 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.226 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.027168 | 4.4163E-03 | 2.3039E-02 | -1.7095E-02 | -2.9339E-02 | 9.9529E-02 | -7.7512E-02 | 0 |
| 3 | -68.822 | -8.0677E-02 | 1.4665E-01 | -1.1445E-01 | -7.0578E-03 | 4.2875E-02 | -3.6527E-02 | 0 |
| 4 | -32.439 | -1.2812E-01 | 8.7887E-02 | 1.9406E-02 | -1.3469E-01 | 4.4865E-02 | 1.5158E-02 | 0 |
| 5 | -8.802 | -1.9572E-02 | 9.9597E-03 | 1.1952E-01 | -2.509E-01 | 1.5331E-01 | -2.4257E-02 | 0 |
| 6 | -89.828 | -2.3676E-02 | -2.1991E-02 | 2.7782E-02 | 1.7926E-03 | -5.6449E-05 | 0 | 0 |
| 7 | 1 | -4.1131E-02 | -2.0921E-02 | -2.2773E-03 | 4.3882E-02 | -1.1873E-05 | 0 | 0 |
| 8 | -3.2429 | -1.0146E-01 | -3.9893E-02 | 2.2123E-02 | -1.8964E-02 | 2.0746E-02 | 6.1208E-02 | -4.847E-02 |
| 9 | 3.3303 | -4.5648E-02 | -4.2874E-02 | 1.9586E-02 | 3.3795E-02 | -2.3182E-03 | 1.1093E-03 | 0 |
| 10 | -3.3077 | -8.1619E-02 | -2.0633E-02 | 1.2212E-01 | -4.4025E-02 | -7.9093E-03 | 2.5948E-03 | 4.5007E-04 |
| 11 | -0.80426 | 1.1978E-01 | -2.6545E-02 | 2.4245E-02 | 8.1061E-03 | -3.4715E-03 | -2.7535E-03 | 7.1272E-04 |
| 12 | -19.814 | -1.2012E-01 | 6.74E-02 | -4.1778E-02 | 2.1037E-02 | -5.8863E-03 | 8.2483E-04 | -4.5893E-05 |
| 13 | -7.3813 | -5.1343E-02 | 1.9885E-02 | -7.864E-03 | 2.1725E-03 | -3.8311E-04 | 3.8278E-05 | -1.6059E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.75 | mm | 0.015 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.69 | mm | 0.0295 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.05 | mm | 0.0564 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 23 | mm | 0.184 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.09 | mm | 0.0487 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.25 | mm | 0.074 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 503.03 | mm | 4.02 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element6` (calculated 541.76): nearly powerless element; printed 503.03, the
  table gives 541.8.
