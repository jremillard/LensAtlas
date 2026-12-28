# Wide-angle lens, 4 elements, 1.94 mm, f/2.4

- lens: US9784945B1/embodiment-5
- source: US9784945B1
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.94
- f_number: 2.4
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 1.94 mm at f/2.4, with a half field of 60 degrees.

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
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.986 | 0.77 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.231 | 1.326 | air | asphere |
| 3 | infinity | 0.144 | air | stop |
| 4 | 3.195 | 1.116 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.437 | 0.588 | air | asphere |
| 6 | -2.266 | 0.626 | 1.535 / 55.7 | element 3, asphere |
| 7 | -1.688 | 0.143 | air | asphere |
| 8 | 2.941 | 0.55 | 1.64 / 23.3 | element 4, asphere |
| 9 | 1.688 | 0.42 | air | asphere |
| 10 | infinity | 0.7 | 1.517 / 64.2 |  |
| 11 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -89.548 | 1.4806E-01 | -8.3923E-02 | 3.6596E-02 | -1.2125E-02 | 2.2387E-03 | -1.6678E-04 |
| 2 | -2.9409 | 2.4889E-01 | 2.5605E-01 | -9.6298E-01 | 1.2772E+00 | -8.421E-01 | 2.2635E-01 |
| 4 | -57.029 | 1.6191E-01 | -5.0193E-01 | 8.5874E-01 | -9.0979E-01 | 3.9963E-01 | 4.0746E-02 |
| 5 | 0.18764 | 8.0079E-02 | -4.3654E-02 | -1.0582E-02 | 1.5989E-02 | 4.2874E-04 | 9.3406E-04 |
| 6 | 0.08697 | 3.1587E-01 | -2.3627E-01 | 2.1671E-01 | -2.2962E-01 | 1.3286E-01 | -2.8086E-02 |
| 7 | -1.04 | 1.9163E-01 | -7.0081E-02 | 1.1811E-01 | -1.4135E-01 | 7.4073E-02 | -1.4298E-02 |
| 8 | -0.4506 | -1.723E-01 | 9.1784E-02 | -2.0389E-01 | 1.8002E-01 | -5.8173E-02 | 5.245E-03 |
| 9 | -0.2736 | -5.1439E-02 | -8.8954E-02 | 6.0375E-02 | -2.0021E-02 | 3.5143E-03 | -2.9355E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.94 | mm | 0.00776 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.01 | mm | 0.0321 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.99 | mm | 0.0159 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.97 | mm | 0.0718 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.47 | mm | 0.0598 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element1` (calculated -3.85957): patent inconsistency; printed R1 -39.986,
  R2 2.231, t 0.770, n 1.544 give f1 = -3.86, printed -4.01, while f and the other elements agree.
