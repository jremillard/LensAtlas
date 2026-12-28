# Miniature camera lens, 8 elements, 3.98 mm, f/1.58

- lens: US10571661B2/embodiment-11
- source: US10571661B2
- example: Embodiment 11, TABLE-US-00050 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.98
- f_number: 1.58
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
assembly, imaging apparatus and electronic device". It has 8 elements and 16 aspheric surfaces. The
focal length is 3.98 mm at f/1.58, with a half field of 38.6 degrees.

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
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.906 | 0.324 | 1.53 / 55.8 | element 1, asphere |
| 2 | 2.733 | 0.288 | air | asphere |
| 3 | infinity | -0.25 | air | stop |
| 4 | 2.737 | 0.532 | 1.535 / 56.3 | element 2, asphere |
| 5 | 9.751 | 0.057 | air | asphere |
| 6 | 14.266 | 0.23 | 1.671 / 19.5 | element 3, asphere |
| 7 | 4.525 | 0.175 | air | asphere |
| 8 | 2.631 | 0.357 | 1.544 / 56 | element 4, asphere |
| 9 | 6.463 | -0.027 | air | asphere |
| 10 | infinity | 0.378 | air |  |
| 11 | -18.515 | 0.3 | 1.66 / 20.4 | element 5, asphere |
| 12 | 10.669 | 0.077 | air | asphere |
| 13 | -4.463 | 0.51 | 1.544 / 56 | element 6, asphere |
| 14 | -1.56 | 0.087 | air | asphere |
| 15 | -886.211 | 0.409 | 1.66 / 20.4 | element 7, asphere |
| 16 | -61.679 | 0.36 | air | asphere |
| 17 | 4.254 | 0.344 | 1.535 / 56.3 | element 8, asphere |
| 18 | 1.176 | 0.4 | air | asphere |
| 19 | infinity | 0.21 | 1.544 / 56 |  |
| 20 | infinity | 0.32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.622 | -7.0102E-03 | -5.5833E-03 | -2.5414E-02 | 2.381E-02 | -1.2296E-02 | 2.4722E-03 | 0 |
| 2 | -1.1154 | 4.8963E-02 | -2.7855E-01 | 3.539E-01 | -1.8535E-01 | 3.4566E-02 | 0 | 0 |
| 4 | 2.0715 | 4.8635E-02 | -2.6057E-01 | 3.4112E-01 | -1.7028E-01 | 2.8099E-02 | 0 | 0 |
| 5 | 53.216 | 3.6335E-02 | -2.0181E-01 | 1.8333E-01 | -7.1143E-02 | 9.0012E-03 | 0 | 0 |
| 6 | 74.686 | 8.8965E-03 | -1.3695E-01 | 1.7252E-01 | -8.5806E-02 | 1.9841E-02 | -3.708E-04 | 0 |
| 7 | -20.955 | -3.0694E-02 | 1.5561E-03 | 4.8772E-02 | -3.1655E-02 | 1.5027E-03 | 6.2432E-03 | 0 |
| 8 | -12.251 | 1.2946E-02 | -3.084E-02 | -4.4962E-02 | 6.9357E-02 | -6.4515E-02 | 2.4185E-02 | 0 |
| 9 | -0.82246 | -1.8018E-02 | -1.7519E-02 | -3.39E-02 | 2.1435E-02 | -2.1916E-02 | 8.6847E-03 | 0 |
| 11 | 42.796 | -2.228E-01 | 2.3945E-01 | -5.3789E-01 | 6.9227E-01 | -4.7473E-01 | 1.4839E-01 | -1.4158E-02 |
| 12 | 38.977 | -3.4769E-01 | 9.4056E-01 | -2.0253E+00 | 2.2819E+00 | -1.3702E+00 | 4.1327E-01 | -4.8576E-02 |
| 13 | 9.2837 | -2.0181E-01 | 1.1466E+00 | -2.5879E+00 | 2.9627E+00 | -1.832E+00 | 5.8001E-01 | -7.3179E-02 |
| 14 | -0.90251 | 1.8893E-01 | -3.493E-01 | 3.3559E-01 | -1.4887E-01 | 3.6933E-03 | 1.8131E-02 | -3.9946E-03 |
| 15 | 90 | 2.6141E-01 | -6.2028E-01 | 7.3115E-01 | -5.9334E-01 | 3.218E-01 | -1.1344E-01 | 2.3298E-02 |
| 16 | -90 | 1.2168E-01 | -2.0132E-01 | 1.4629E-01 | -7.0598E-02 | 2.0528E-02 | -3.1916E-03 | 2.027E-04 |
| 17 | -4.6272 | -4.411E-01 | 3.5232E-01 | -1.9124E-01 | 5.6078E-02 | -2.0232E-03 | -3.65E-03 | 1.066E-03 |
| 18 | -6.8156 | -1.8251E-01 | 1.2979E-01 | -6.2378E-02 | 1.822E-02 | -2.8624E-03 | 1.2493E-04 | 2.9463E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | 0 | 0 |
| 14 | 0 | 0 |
| 15 | -2.1203E-03 | 0 |
| 16 | 0 | 0 |
| 17 | -1.2429E-04 | 5.4327E-06 |
| 18 | -4.6422E-06 | 2.0448E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.98 | mm | 0.0159 | printed | TABLE-US-00050 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.46 | mm | 0.0837 | printed | TABLE-US-00050 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.93 | mm | 0.0554 | printed | TABLE-US-00050 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.98 | mm | 0.0798 | printed | TABLE-US-00050 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.9 | mm | 0.0632 | printed | TABLE-US-00050 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.21 | mm | 0.0817 | printed | TABLE-US-00050 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.15 | mm | 0.0332 | printed | TABLE-US-00050 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 100.43 | mm | 0.803 | printed | TABLE-US-00050 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -3.16 | mm | 0.0253 | printed | TABLE-US-00050 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
