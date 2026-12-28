# Miniature camera lens, 6 elements, 3.495 mm, f/1.82

- lens: US12105266B2/embodiment-2
- source: US12105266B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.495
- f_number: 1.82
- half_field_deg: 42.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.495 mm at f/1.82, with a half field
of 42.05 degrees.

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
- Half field: 42.055 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.363 | air | stop in the patent, stop |
| 2 | 1.382 | 0.501 | 1.618 / 63.4 | 1 in the patent, element 1, asphere |
| 3 | 3.32 | 0.134 | air | 2 in the patent, asphere |
| 4 | 10.003 | 0.203 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 5.373 | 0.21 | air | 4 in the patent, asphere |
| 6 | -302.11 | 0.296 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -233.585 | 0.171 | air | 6 in the patent, asphere |
| 8 | 5.432 | 0.24 | 1.6153 / 25.94 | 7 in the patent, element 4, asphere |
| 9 | 4.089 | 0.327 | air | 8 in the patent, asphere |
| 10 | 12.497 | 0.634 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -1.385 | 0.254 | air | 10 in the patent, asphere |
| 12 | -3.871 | 0.343 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 1.424 | 0.283 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.486 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.6269 | 1.7715E-02 | 1.3746E-01 | -6.2372E-01 | 1.8729E+00 | -3.5138E+00 | 4.0073E+00 | -2.6404E+00 |
| 3 | 10.431 | -8.3525E-02 | -6.2679E-02 | -1.2315E-01 | 1.399E+00 | -6.4588E+00 | 1.537E+01 | -2.0507E+01 |
| 4 | 75.494 | -9.249E-02 | 1.8246E-01 | -9.8491E-01 | 5.5876E+00 | -1.7369E+01 | 3.2184E+01 | -3.5277E+01 |
| 5 | 6.3791 | -1.8339E-02 | 4.4989E-02 | 1.7072E+00 | -1.5072E+01 | 7.8626E+01 | -2.3937E+02 | 4.2296E+02 |
| 6 | -999 | -1.0165E-01 | -7.9895E-02 | 1.564E+00 | -1.3397E+01 | 5.9258E+01 | -1.5769E+02 | 2.5333E+02 |
| 7 | 999 | -1.9137E-01 | -8.014E-02 | 2.9833E+00 | -1.8939E+01 | 6.1999E+01 | -1.218E+02 | 1.4382E+02 |
| 8 | -382.52 | -1.8775E-01 | -8.4721E-01 | 4.9966E+00 | -1.7307E+01 | 3.8497E+01 | -5.608E+01 | 5.1596E+01 |
| 9 | -35.638 | -3.452E-01 | 4.6975E-01 | -1.3E+00 | 3.1203E+00 | -5.2203E+00 | 5.6015E+00 | -3.549E+00 |
| 10 | 24.723 | -3.2411E-02 | -5.0849E-02 | 6.5715E-02 | -4.8835E-02 | -1.0729E-02 | 3.2412E-02 | -1.6286E-02 |
| 11 | -3.0203 | 9.2297E-02 | -2.2061E-01 | 3.7506E-01 | -3.4075E-01 | 1.7869E-01 | -5.6579E-02 | 1.071E-02 |
| 12 | -0.80994 | -3.3204E-01 | 3.2509E-01 | -1.8841E-01 | 8.1678E-02 | -2.5582E-02 | 5.4087E-03 | -7.2188E-04 |
| 13 | -10.823 | -1.9179E-01 | 1.6434E-01 | -1.0161E-01 | 4.2318E-02 | -1.1912E-02 | 2.2064E-03 | -2.5597E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 8.3299E-01 | -7.8031E-02 |
| 3 | 1.4533E+01 | -4.3005E+00 |
| 4 | 2.1182E+01 | -5.3376E+00 |
| 5 | -4.0245E+02 | 1.6024E+02 |
| 6 | -2.2768E+02 | 8.8391E+01 |
| 7 | -9.4327E+01 | 2.6507E+01 |
| 8 | -2.7036E+01 | 6.1071E+00 |
| 9 | 1.1995E+00 | -1.6672E-01 |
| 10 | 3.4298E-03 | -2.7035E-04 |
| 11 | -1.1176E-03 | 4.9496E-05 |
| 12 | 5.4721E-05 | -1.7957E-06 |
| 13 | 1.6899E-05 | -4.8689E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.495 | mm | 0.014 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.478 | mm | 0.0278 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.475 | mm | 0.14 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1882.648 | mm | 15.1 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -28.659 | mm | 0.229 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.32 | mm | 0.0186 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.898 | mm | 0.0152 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.055 deg | 3.269 | mm | 0.0654 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -17.6359): focal length evidently computed at the 550
  nm 'd line' the patent defines, printed index is the true d-line value (about 1% low).
- **Doubtful value** `ih` (calculated 3.33723): the printed height may be that of the image sensor,
  or a rounded field angle.
