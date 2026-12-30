# Miniature camera lens, 6 elements, 3.622 mm, f/2

- lens: US10345558B2/embodiment-6
- source: US10345558B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.622
- f_number: 2
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.622 mm at f/2, with a
half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.229 | air | stop |
| 2 | 1.651 | 0.467 | 1.535 / 55.7 | element 1, asphere |
| 3 | -23.502 | 0.045 | air | asphere |
| 4 | 3.323 | 0.25 | 1.636 / 23.9 | element 2, asphere |
| 5 | 1.535 | 0.335 | air | asphere |
| 6 | -8.835 | 0.351 | 1.535 / 55.7 | element 3, asphere |
| 7 | -3.774 | 0.103 | air | asphere |
| 8 | -6.426 | 0.295 | 1.535 / 55.7 | element 4, asphere |
| 9 | -5.741 | 0.156 | air | asphere |
| 10 | -1.579 | 0.362 | 1.636 / 23.9 | element 5, asphere |
| 11 | -1.629 | 0.03 | air | asphere |
| 12 | 2.528 | 0.7 | 1.535 / 55.7 | element 6, asphere |
| 13 | 2.763 | 0.293 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 1.198 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.076761 | 1.0229E-02 | 2.2383E-02 | -3.8862E-02 | -2.0169E-03 | 1.0701E-01 | -8.53E-02 | 0 |
| 3 | 0 | -2.9831E-02 | 1.451E-01 | -1.6046E-01 | 3.0742E-02 | 8.6662E-02 | -6.0718E-02 | 0 |
| 4 | -51.921 | -6.5735E-02 | 8.081E-02 | 4.4865E-02 | -1.7856E-01 | 7.2563E-02 | 3.3107E-02 | 0 |
| 5 | -5.8498 | -5.2191E-04 | 1.9194E-02 | 1.6754E-01 | -2.8341E-01 | 1.8596E-01 | -1.8621E-02 | 0 |
| 6 | 0 | -1.2069E-02 | -4.6806E-02 | -2.196E-04 | 6.4009E-02 | 2.6372E-03 | -1.1167E-03 | 0 |
| 7 | -27.869 | -4.3722E-02 | -7.3604E-02 | 1.686E-02 | 1.6843E-03 | 2.1119E-02 | 5.0337E-03 | 0 |
| 8 | 0 | -1.0246E-01 | -1.0239E-01 | 6.449E-02 | -4.5496E-02 | 3.1394E-02 | 6.6668E-02 | -4.8446E-02 |
| 9 | 11.768 | -1.4653E-01 | -2.3802E-02 | 2.6779E-02 | 3.1569E-02 | -1.1502E-02 | -8.3019E-04 | 7.4691E-04 |
| 10 | -10.578 | -7.6059E-02 | -3.4854E-02 | 9.7574E-02 | -4.7492E-02 | -9.0779E-04 | 4.2697E-03 | -2.7309E-03 |
| 11 | -0.43806 | 7.4517E-02 | -5.056E-02 | 2.76E-02 | 9.3154E-03 | -4.3944E-03 | -3.6443E-03 | 1.2491E-03 |
| 12 | -5.3651 | -1.7089E-01 | 9.1628E-02 | -6.5902E-02 | 3.8512E-02 | -1.2223E-02 | 1.9075E-03 | -1.1509E-04 |
| 13 | -4.3753 | -8.5291E-02 | 2.9505E-02 | -1.3583E-02 | 4.4673E-03 | -9.0805E-04 | 1.019E-04 | -4.6967E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6224 | mm | 0.0145 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The aspheric table was read again from the text of the patent in the second check: values of
  surfaces 8 to 13 were missing or had been read wrongly.
