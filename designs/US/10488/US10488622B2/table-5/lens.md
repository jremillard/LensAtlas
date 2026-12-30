# Miniature camera lens, 7 elements, 4.096 mm, f/2.3

- lens: US10488622B2/table-5
- source: US10488622B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.096
- f_number: 2.3
- half_field_deg: 37.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 4.096 mm at f/2.3, with a half field of
37.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.076 behind surface 1, as printed in the patent.
- F-number 2.3 (focal length divided by entrance pupil diameter).
- Half field: 37.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1011 | 0.18 | 1.6713 / 19.24 | element 1, asphere |
| 2 | 0.7992 | 0.35 | air | asphere |
| 3 | 2.5800 | 0.65 | 1.5445 / 55.99 | element 2, asphere |
| 4 | -17.2604 | 0.03 | air | asphere |
| 5 | -2710.1770 | 0.304 | 1.6713 / 19.24 | element 3, asphere |
| 6 | 3673.1129 | 0.219 | air | asphere |
| 7 | 3.6706 | 0.687 | 1.6713 / 19.24 | element 4, asphere |
| 8 | 3.5602 | 0.351 | air | asphere |
| 9 | -13.6172 | 1.049 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -0.9197 | 0.02 | air | asphere |
| 11 | 5.5486 | 0.216 | 1.7290 / 54.04 | element 6, asphere |
| 12 | 3.9826 | 0.1 | air | asphere |
| 13 | 3.8998 | 0.304 | 1.5352 / 56.12 | element 7, asphere |
| 14 | 0.8883 | 1.154 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 16 | infinity | 0.904 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.179 | -3.9291E-02 | -1.5291E-02 | 1.6017E-02 | 1.1327E-02 | -2.1395E-02 | 8.3173E-03 | 0 |
| 2 | -3.212 | 4.2034E-02 | -3.1983E-02 | -5.5924E-02 | 7.4097E-02 | 1.3913E-01 | -1.5497E-01 | 0 |
| 3 | -12.789 | -4.9781E-02 | -4.0018E-02 | 1.2008E-02 | 2.3665E-02 | -5.2887E-02 | 8.6536E-03 | 0 |
| 4 | 258.14 | -1.316E-01 | 1.4041E-02 | -8.4923E-03 | 9.3338E-04 | -1.7727E-02 | -2.273E-02 | 2.0901E-02 |
| 5 | 0 | 4.5881E-02 | 1.1826E-03 | -7.3854E-03 | -1.2794E-02 | 1.5931E-03 | 3.5574E-03 | -1.8789E-03 |
| 6 | 0 | -3.2145E-02 | 1.1807E-02 | -1.4565E-03 | 6.0512E-04 | -2.1804E-03 | 5.6264E-04 | -4.6708E-04 |
| 7 | -18.601 | -1.063E-01 | -1.5389E-02 | -5.0313E-03 | 1.215E-02 | 5.8732E-03 | -8.9923E-06 | -1.5444E-03 |
| 8 | 4.2539 | -2.8803E-02 | -1.5134E-02 | 2.6737E-04 | -8.2624E-04 | 2.463E-04 | 0 | 0 |
| 9 | -143.95 | 1.9618E-02 | 1.9952E-02 | -1.0254E-02 | -6.2854E-04 | 6.5859E-04 | 0 | 0 |
| 10 | -3.9029 | -6.9329E-02 | 2.423E-02 | -1.7266E-03 | 5.9108E-04 | 0 | 0 | 0 |
| 11 | 4.4732 | -1.8923E-02 | 1.9067E-03 | 5.9917E-04 | -2.0044E-04 | 0 | 0 | 0 |
| 12 | -0.23882 | -5.7732E-04 | -3.2913E-04 | -4.6661E-04 | 2.8712E-05 | 0 | 0 | 0 |
| 13 | -1.5258 | -4.2037E-03 | -1.5244E-03 | 4.3988E-05 | -1.1532E-04 | 0 | 0 | 0 |
| 14 | -5.2253 | -8.0015E-03 | 2.0157E-03 | -3.6193E-04 | 4.8378E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.096 | mm | 0.0164 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.55 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 0.92 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
