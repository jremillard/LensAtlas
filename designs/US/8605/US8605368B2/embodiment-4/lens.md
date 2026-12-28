# Miniature camera lens, 5 elements, 2.19 mm, f/2.6

- lens: US8605368B2/embodiment-4
- source: US8605368B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.19
- f_number: 2.6
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.19 mm at f/2.6, with a
half field of 37.3 degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.902328 | 0.33 | 1.544 / 55.9 | element 1, asphere |
| 2 | -5.3414 | -0.01 | air | asphere |
| 3 | infinity | 0.051 | air | stop |
| 4 | -2.482729 | 0.178 | 1.64 / 23.3 | element 2, asphere |
| 5 | -43.059786 | 0.21 | air | asphere |
| 6 | -2.285083 | 0.194 | 1.64 / 23.3 | element 3, asphere |
| 7 | -8.120171 | 0.122 | air | asphere |
| 8 | -2.091947 | 0.455 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.481529 | 0.198 | air | asphere |
| 10 | -1.367431 | 0.21 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.849174 | 0.3 | air | asphere |
| 12 | infinity | 0.1 | 1.517 / 64.2 |  |
| 13 | infinity | 0.309 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -5.89765 | 8.28802E-01 | -2.06925E+00 | 8.53854E-01 | -5.93975E+00 | -2.47996E+01 | 1.58054E+01 |
| 2 | -4.24732 | -2.37337E-01 | -4.46253E-01 | -2.52058E+00 | 6.59751E+00 | -2.74755E+01 | 3.4765E+01 |
| 4 | -41.7253 | 2.05446E-01 | 1.45391E+00 | -3.46751E+00 | -4.84995E+00 | 9.14297E+01 | -6.60375E+01 |
| 5 | -50 | 5.67085E-01 | 5.8569E-02 | 1.03857E+00 | -1.03225E+01 | 3.08164E+01 | 8.76484E+00 |
| 6 | -1 | -1.12544E+00 | -1.00576E+00 | 5.09222E+00 | -1.07257E+01 | 3.24352E+00 | -1.77957E+01 |
| 7 | -1 | -6.65942E-01 | -4.5746E-01 | 2.40547E+00 | -7.90028E-01 | 7.56914E+00 | -9.32111E-01 |
| 8 | 3.68932 | 3.08723E-02 | 4.76861E-01 | -3.52602E+00 | 1.0296E+01 | -1.12056E+01 | 1.93348E+00 |
| 9 | -3.02326 | -4.52865E-01 | 1.40491E+00 | -1.80218E+00 | 2.06271E+00 | -1.44895E+00 | -4.50982E-02 |
| 10 | -23.8892 | -1.35613E-01 | -1.00585E-01 | 1.99674E-01 | -3.43951E-02 | -2.61751E-02 | 3.86614E-03 |
| 11 | -11.4655 | -2.24319E-01 | 1.6469E-01 | -1.16211E-01 | 4.85854E-02 | -1.27042E-02 | 1.87772E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.19 | mm | 0.00876 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.45 | mm | 0.0116 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.13 | mm | 0.033 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.04 | mm | 0.0403 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.07 | mm | 0.00856 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -0.95 | mm | 0.0076 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
