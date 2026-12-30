# Miniature camera lens, 6 elements, 4.271 mm, f/2.2

- lens: US10935764B2/embodiment-1
- source: US10935764B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.271
- f_number: 2.2
- half_field_deg: 42.325
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.271 mm at f/2.2, with a half field of
42.325 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.22 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.325 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.936 | 0.469 | 1.5449 / 55.93 | element 1, asphere |
| 2 | 10.393 | 0.04 | air | asphere |
| 3 | 5.119 | 0.25 | 1.8081 / 22.76 | element 2, asphere |
| 4 | 3.612 | 0.409 | air | asphere |
| 5 | -3.608 | 0.23 | 1.6613 / 20.37 | element 3, asphere |
| 6 | -9.985 | 0.075 | air | asphere |
| 7 | 5.966 | 0.519 | 1.5352 / 56.09 | element 4, asphere |
| 8 | -24.316 | 0.639 | air | asphere |
| 9 | 12.583 | 0.596 | 1.5352 / 56.09 | element 5, asphere |
| 10 | -1.881 | 0.767 | air | asphere |
| 11 | -1.96 | 0.31 | 1.755 / 52.32 | element 6, asphere |
| 12 | 7.198 | 0.221 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.7441E-01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | -551.37 | 1.3335E-02 | 7.4601E-03 | -1.3986E-02 | 1.6960E-02 | -4.6455E-03 | 6.1043E-04 | 2.0175E-03 |
| 3 | -66.526 | -3.1846E-03 | -2.7096E-03 | 2.0416E-02 | 3.1508E-03 | -1.0652E-02 | 1.9887E-02 | -1.6885E-03 |
| 4 | 2.7735 | -2.2706E-02 | 4.3647E-03 | 7.8481E-03 | 1.0181E-02 | 2.2249E-03 | -8.1575E-03 | 4.8970E-03 |
| 5 | 6.1039 | -5.8704E-02 | -9.0464E-03 | 5.5971E-03 | -1.1275E-02 | -8.1396E-03 | 6.9263E-03 | -5.7316E-03 |
| 6 | 52.676 | -7.2872E-03 | -7.0496E-02 | 1.1892E-02 | 2.5670E-02 | -2.9318E-02 | -3.9327E-02 | 3.0422E-02 |
| 7 | -107.03 | -6.2679E-02 | 4.3923E-02 | 2.2089E-02 | -1.3366E-02 | 3.3341E-03 | -4.4474E-03 | 2.5950E-03 |
| 8 | 140.71 | -1.1685E-01 | 5.5579E-02 | 2.6737E-04 | -1.7709E-03 | -1.1777E-04 | -1.2554E-04 | 1.1461E-04 |
| 9 | 0.0 | -1.0504E-01 | 4.2523E-03 | -1.1917E-03 | 1.2514E-03 | -1.1950E-03 | 4.2055E-04 | 4.5884E-04 |
| 10 | -0.47218 | -3.6381E-02 | 7.2303E-03 | -4.8413E-03 | 6.8216E-04 | -7.3411E-05 | -1.2855E-05 | 8.0828E-06 |
| 11 | -4.9693 | 4.6222E-02 | 4.8394E-03 | -1.9065E-03 | 2.5469E-04 | -7.3620E-06 | -9.7145E-07 | 4.9424E-08 |
| 12 | 4.1971 | -3.6566E-02 | 7.4499E-03 | 8.2715E-05 | -6.6947E-05 | -6.2412E-06 | 1.3001E-06 | -4.3445E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.271 | mm | 0.0171 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The aspheric terms were missing in the file. They are now read from the patent.
- Surface 1: the text prints the headings of the columns in place of the terms A4 to A16. Only K is
  known. The terms are missing here until the page image can be read.
