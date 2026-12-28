# Miniature camera lens, 5 elements, 3.57 mm, f/2.45

- lens: US8611023B2/embodiment-8
- source: US8611023B2
- example: Embodiment 8, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.57
- f_number: 2.45
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.57 mm at f/2.45, with a
half field of 32 degrees.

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
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.019 | air | stop |
| 2 | 1.9432 | 0.722 | 1.544 / 55.9 | element 1, asphere |
| 3 | -3.9492 | 0.184 | air | asphere |
| 4 | -4.5042 | 0.252 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.5909 | 0.226 | air | asphere |
| 6 | 4.0842 | 0.327 | 1.634 / 23.8 | element 3, asphere |
| 7 | 5.3211 | 0.178 | air | asphere |
| 8 | 15.7431 | 1.025 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.16806 | 0.376 | air | asphere |
| 10 | -4.1392 | 0.25 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.2467 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.202 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -11.3818 | 1.62988E-01 | -2.38766E-01 | 2.06743E-01 | -1.83317E-01 | 3.40938E-02 | -2.44535E-02 |
| 3 | -12.1641 | -6.8714E-02 | -8.33633E-02 | -1.66245E-02 | 9.1959E-02 | -8.40824E-02 | 1.76471E-03 |
| 4 | -15.7754 | -5.43625E-02 | -1.26313E-01 | 3.56195E-01 | -6.81674E-01 | 8.26486E-01 | -3.89736E-01 |
| 5 | -12.6285 | -5.87522E-02 | -4.13272E-02 | 1.6907E-01 | -4.41673E-01 | 3.99915E-01 | -1.45061E-01 |
| 6 | -10.8923 | -1.80284E-01 | -1.10921E-01 | 2.92292E-01 | -3.95361E-01 | 1.73856E-01 | -1.15705E-03 |
| 7 | -1 | -1.56715E-01 | -7.21079E-02 | 1.28745E-01 | -6.22381E-02 | 4.7828E-02 | -9.05141E-03 |
| 8 | -1 | -1.80764E-02 | 4.65272E-02 | -2.161E-01 | 3.00532E-01 | -1.72749E-01 | 3.59827E-02 |
| 9 | -5.41695 | -5.10474E-02 | 1.28789E-01 | -1.30904E-01 | 6.61271E-02 | -1.66789E-02 | 1.28276E-03 |
| 10 | 2.75868 | -5.89023E-02 | -3.80438E-02 | 3.42089E-02 | -9.97886E-03 | -2.47282E-03 | 1.04258E-03 |
| 11 | -7.30254 | -1.05143E-01 | 3.67693E-02 | -1.12748E-02 | 1.90107E-03 | -2.65897E-04 | 3.17118E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.57 | mm | 0.0143 | printed | TABLE-US-00022 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.5 | mm | 0.051 | printed | TABLE-US-00022 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.11 | mm | 0.0249 | printed | TABLE-US-00022 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 25.13 | mm | 0.201 | printed | TABLE-US-00022 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.04 | mm | 0.0163 | printed | TABLE-US-00022 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.73 | mm | 0.0138 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
