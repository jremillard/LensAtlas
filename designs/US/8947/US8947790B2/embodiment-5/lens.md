# Miniature camera lens, 5 elements, 3.6 mm, f/2

- lens: US8947790B2/embodiment-5
- source: US8947790B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- f_number: 2
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.6 mm at f/2, with a half field of
38.3 degrees.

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
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.324 | air | stop |
| 2 | 1.446 | 0.467 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.557 | 0.056 | air | asphere |
| 4 | 1.974 | 0.237 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.073 | 0.517 | air | asphere |
| 6 | -4.918 | 0.39 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.593 | 0.45 | air | asphere |
| 8 | 16.03 | 0.342 | 1.614 / 25.6 | element 4, asphere |
| 9 | 22.835 | 0.191 | air | asphere |
| 10 | 1.818 | 0.775 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.269 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.271 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.034857 | -9.2006E-03 | 9.896E-02 | -2.303E-01 | 3.2098E-01 | -1.9821E-01 | 5.0767E-02 | -4.7575E-03 |
| 3 | -30 | -9.8419E-02 | -1.0748E-01 | 7.7178E-01 | -1.3847E+00 | 1.2548E+00 | -4.6709E-01 | -5.2672E-02 |
| 4 | -8.1362 | -2.4576E-01 | 2.906E-02 | 6.9202E-01 | -1.1664E+00 | 9.5959E-01 | -4.0357E-01 | -1.9694E-02 |
| 5 | -2.4616 | -6.0867E-02 | -9.621E-03 | 3.0979E-01 | -7.0834E-02 | -2.6643E-01 | 2.279E-01 | -5.184E-10 |
| 6 | 4.3945 | -1.1634E-01 | -1.6454E-01 | -2.2245E-01 | 2.1155E+00 | -5.0342E+00 | 5.2589E+00 | -1.931E+00 |
| 7 | 0.72586 | -1.002E-01 | -8.7187E-02 | -5.4538E-01 | 1.9145E+00 | -2.6651E+00 | 1.7422E+00 | -4.1555E-01 |
| 8 | 4.2862 | 2.7834E-01 | -5.5744E-01 | 5.4027E-01 | -3.8024E-01 | 1.5761E-01 | -3.2009E-02 | 2.1949E-03 |
| 9 | 5 | 1.4014E-01 | -1.8074E-01 | 9.1521E-02 | -3.805E-02 | 1.2254E-02 | -2.1605E-03 | 1.4392E-04 |
| 10 | -2.4143 | -3.3964E-01 | 2.0226E-01 | -7.194E-02 | 1.6715E-02 | -2.432E-03 | 1.9959E-04 | -7.0364E-06 |
| 11 | -4.0728 | -1.493E-01 | 8.632E-02 | -3.8714E-02 | 1.1317E-02 | -1.9606E-03 | 1.7964E-04 | -6.652E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.33 | mm | 0.0426 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 34.07 | mm | 0.273 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 22.19 | mm | 0.178 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 85.93 | mm | 0.687 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.33 | mm | 0.123 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
