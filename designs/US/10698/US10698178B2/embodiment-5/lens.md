# Camera lens, 7 elements, 12 mm, f/2.85

- lens: US10698178B2/embodiment-5
- source: US10698178B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- f_number: 2.85
- half_field_deg: 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly, image
capturing unit and electronic device". It has 7 elements and 12 aspheric surfaces. The focal length
is 12 mm at f/2.85, with a half field of 12.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.578 | 0.5 | 1.518 / 63.5 | element 1, asphere |
| 2 | 42.628 | 0.049 | air | asphere |
| 3 | 2.951 | 2.407 | 1.507 / 70.5 | element 2, asphere |
| 4 | -56.995 | -0.039 | air | asphere |
| 5 | infinity | 0.317 | air | stop |
| 6 | -5.286 | 0.426 | 1.582 / 30.2 | element 3, asphere |
| 7 | 2.791 | 0.055 | air | asphere |
| 8 | 2.002 | 0.467 | 1.53 / 58 | element 4, asphere |
| 9 | 3.234 | 0.5 | air | asphere |
| 10 | 5.239 | 0.35 | 1.614 / 26 | element 5, asphere |
| 11 | 2.347 | 0.05 | 1.485 / 53.2 | element 6, asphere |
| 12 | 2.525 | 0.495 | 1.669 / 19.4 | element 7, asphere |
| 13 | 7.29 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 5.126 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -89.008 | -8.1368E-04 | 3.9752E-03 | -3.685E-03 | 1.3694E-03 | -2.5973E-04 | 2.4587E-05 | -9.2155E-07 |
| 2 | -99 | 8.7446E-03 | -3.1557E-03 | -1.4207E-03 | 1.127E-03 | -2.8061E-04 | 3.0943E-05 | -1.2885E-06 |
| 3 | 0.053136 | 7.0194E-03 | -6.2136E-03 | 1.492E-03 | 3.6991E-05 | -7.8798E-05 | 1.3151E-05 | -8.0988E-07 |
| 4 | 97.165 | 2.8192E-02 | -6.1882E-02 | 5.6118E-02 | -2.8462E-02 | 8.1852E-03 | -1.2632E-03 | 8.1749E-05 |
| 6 | -34.274 | 1.7248E-01 | -3.2534E-01 | 3.4635E-01 | -2.1576E-01 | 7.8069E-02 | -1.5265E-02 | 1.2517E-03 |
| 7 | 2.9279 | 1.8541E-01 | -8.5633E-02 | -6.8147E-01 | 1.3678E+00 | -1.1097E+00 | 4.2349E-01 | -6.314E-02 |
| 8 | 0.82739 | -8.6469E-02 | 4.3286E-01 | -1.3106E+00 | 1.8117E+00 | -1.2711E+00 | 4.4711E-01 | -6.3384E-02 |
| 9 | 4.3597 | -1.4792E-01 | 3.3475E-01 | -4.9193E-01 | 4.7991E-01 | -2.8047E-01 | 9.5655E-02 | -1.5705E-02 |
| 10 | 1.8126 | -7.9172E-02 | 1.2425E-01 | -1.5119E-01 | 1.0723E-01 | -4.0762E-02 | 8.3805E-03 | -7.7674E-04 |
| 11 | -51.819 | 1.9249E-01 | 4.4755E-01 | -1.2099E+00 | 1.2081E+00 | -6.6123E-01 | 1.9163E-01 | -2.2624E-02 |
| 12 | -6.031 | -2.401E-02 | 5.5226E-01 | -1.1885E+00 | 1.2049E+00 | -6.8389E-01 | 2.0458E-01 | -2.4917E-02 |
| 13 | 4.1007 | -3.9273E-02 | 3.6174E-02 | -7.4491E-02 | 8.2845E-02 | -4.8117E-02 | 1.4089E-02 | -1.6369E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 111.1 | mm | 0.889 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.61 | mm | 0.0449 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.08 | mm | 0.0246 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.76 | mm | 0.0701 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.26 | mm | 0.0581 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 5.54 | mm | 0.0443 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
