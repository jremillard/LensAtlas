# Miniature camera lens, 5 elements, 4.107 mm

- lens: US9335515B2/example-3
- source: US9335515B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.107
- f_number: 2.25
- half_field_deg: 36.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging device
provided with the same". It has 5 elements and 10 aspheric surfaces. The focal length is 4.107 mm.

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
- Half field: 36.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.33019 | 0.64 | 1.544 / 55.9 | element 1, asphere |
| 2 | 13.00576 | 0.017 | air | asphere |
| 3 | infinity | 0.11 | air | stop |
| 4 | -19.96283 | 0.208 | 1.64 / 23.3 | element 2, asphere |
| 5 | 4.70931 | 0.538 | air | asphere |
| 6 | -9.00005 | 0.421 | 1.634 / 23.8 | element 3, asphere |
| 7 | -11.58373 | 0.4 | air | asphere |
| 8 | -2.42579 | 0.42 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.14676 | 0.25 | air | asphere |
| 10 | 6.33446 | 0.4 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.09842 | 0.432 | air | asphere |
| 12 | infinity | 0.259 | 1.517 / 64.2 |  |
| 13 | infinity | 0.396 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -3.7167344 | 1.8392851E-01 | -7.8750441E-02 | 4.5349405E-02 | -5.0208953E-02 | 3.5542652E-03 | -4.5175404E-03 |
| 2 | 23.828906 | -6.9417152E-02 | 2.3082245E-04 | 5.0665709E-03 | -4.2681101E-03 | 7.9636336E-03 | -6.1201512E-03 |
| 4 | 17.177004 | -3.6526402E-03 | 9.1105812E-02 | 1.3566591E-01 | -1.9314281E-01 | 1.1905923E-01 | 2.423066E-02 |
| 5 | 32.354754 | 3.90404E-02 | 1.2597996E-01 | 7.8395955E-02 | -2.0296054E-01 | 2.1861946E-01 | -1.6436999E-01 |
| 6 | 56.263834 | -1.4879486E-01 | -6.6483424E-02 | 1.738544E-01 | -1.7575461E-01 | -1.2856326E-02 | 0 |
| 7 | 87.655006 | -1.784685E-01 | 1.1792987E-02 | 3.1098349E-02 | -8.1888972E-03 | -2.9300623E-03 | 0 |
| 8 | 2.1367076 | -1.2716327E-01 | 7.0799416E-04 | -4.8421185E-02 | 6.4425772E-02 | -2.2918373E-02 | 4.2840387E-03 |
| 9 | -4.7390047 | -8.9905701E-02 | 4.5136174E-02 | -3.7459976E-02 | 1.288349E-02 | -2.2243605E-03 | 3.245502E-04 |
| 10 | -393.78092 | -1.744742E-03 | -1.1454395E-02 | 3.1374807E-03 | -1.6369555E-04 | -2.3908018E-05 | 2.2765469E-06 |
| 11 | -8.209754 | -3.7846008E-02 | 6.5017518E-03 | -1.6411915E-03 | 2.8889599E-04 | -3.0102587E-05 | 1.518082E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.107 | mm | 0.0164 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.999 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
