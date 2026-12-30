# Miniature camera lens, 5 elements, 3.9177 mm, f/2.511

- lens: US9535238B2/table-9
- source: US9535238B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9177
- f_number: 2.511
- half_field_deg: 36
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.9177 mm at f/2.511, with a half field of 36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.07 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + ... + C14 r¹⁴ in mm at the
  design wavelength of 546.07 nm, first order. A negative C2 focuses. The patent calls the
  coefficients B2 to B14.

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.511 (focal length divided by entrance pupil diameter).
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6039 | 0.6453 | 1.5386 / 56.1 | element 1, asphere |
| 2 | -21.4525 | 0.0577 | air | asphere, diffractive |
| 3 | 6.1999 | 0.29 | 1.6242 / 25.4 | element 2, asphere |
| 4 | 1.9099 | 0.3488 | air | asphere |
| 5 | 13.9028 | 0.441 | 1.5386 / 56.1 | element 3, asphere |
| 6 | -24.9881 | 0.307 | air | asphere |
| 7 | -1.6946 | 0.4923 | 1.5386 / 56.1 | element 4, asphere |
| 8 | -0.9116 | 0.2312 | air | asphere |
| 9 | 19.7484 | 0.587 | 1.5386 / 56.1 | element 5, asphere, diffractive |
| 10 | 1.1760 | 0.659 | air | asphere |
| 11 | infinity | 0.3 | 1.5201 / 64.0 | filter or cover glass |
| 12 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.9888 | 5.3294E-02 | -7.606E-03 | -4.198E-03 | -3.5497E-02 | 6.9878E-02 | -7.456E-02 | 0 |
| 2 | -99 | -7.9888E-02 | 4.6038E-01 | -1.5781E+00 | 2.5008E+00 | -1.8543E+00 | 1.436E-01 | 3.2651E-01 |
| 3 | 40.4698 | -1.145E-01 | 3.02E-01 | -6.3178E-01 | 5.1482E-01 | -9.7653E-02 | -1.1372E-01 | 0 |
| 4 | -0.39589 | -5.7788E-02 | 2.1259E-01 | -1.9955E-01 | 2.0745E-02 | 1.8085E-01 | -1.0399E-01 | 0 |
| 5 | 77.2109 | -9.3255E-02 | 2.0773E-02 | -1.6868E-01 | 5.0605E-01 | -6.0462E-01 | 2.8906E-01 | 0 |
| 6 | 7.2418 | -4.9855E-02 | -1.07E-03 | -8.764E-02 | 3.0308E-02 | 5.2107E-02 | -7.8664E-02 | 3.8876E-02 |
| 7 | 1.0609 | 1.4197E-01 | -9.968E-02 | 1.6369E-01 | -1.4844E-01 | 1.7614E-02 | 3.2681E-02 | 0 |
| 8 | -3.8097 | -1.5947E-01 | 1.1578E-01 | -6.225E-04 | -1.4136E-02 | 6.1199E-03 | 1.7114E-03 | -1.343E-03 |
| 9 | 55.6947 | -1.3168E-01 | 8.0205E-03 | 3.2145E-02 | -1.4624E-02 | 7.096E-04 | 8.428E-04 | -1.42E-04 |
| 10 | -8.1262 | -8.0753E-02 | 2.0016E-02 | -3.672E-03 | 3.381E-04 | -4E-05 | 7.17E-06 | -7.37E-07 |

Diffractive surface:

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.685E-03 | 1.529E-02 | -1.3846E-01 | 5.4321E-01 | -1.0665E+00 | 1.0458E+00 | -4.0622E-01 |
| 9 | -1.242E-03 | 2.1E-03 | -4.93E-04 | -5.84E-05 | -5.74E-07 | 2.27E-06 | 1.05E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9177 | mm | 0.0157 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Table 10 prints A6 = 2.0773E-02 for surface 3, the same number as for surface 5. The other
  embodiments have 0.25 to 0.32 there. With 0.302 the picture is sharp over the whole field, so that
  value is used here; the true number is lost.
- B14 of surface 2 is printed as -4.0622E+00. The other embodiments have -0.20 to -0.39, and only
  -0.40622 gives a sharp picture. That value is used here.
- The table with the second set of coefficients is headed "Fifth surface". The lens table and the
  text put it on surface 9, and with that the focal length and the image distance follow.
