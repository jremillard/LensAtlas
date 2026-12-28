# Miniature camera lens, 7 elements, 6.724 mm, f/1.48

- lens: US11947080B2/embodiment-4
- source: US11947080B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.724
- f_number: 1.48
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Changzhou Raytech Optronics Co., Ltd. from the patent "Camera optical
lens". It has 7 elements and 14 aspheric surfaces. The focal length is 6.724 mm at f/1.48, with a
half field of 41.5 degrees.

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
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.025 | air | stop in the patent, stop |
| 2 | 2.941 | 1.148 | 1.5357 / 74.64 | 1 in the patent, element 1, asphere |
| 3 | 8.391 | 0.194 | air | 2 in the patent, asphere |
| 4 | 6.624 | 0.351 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 5.456 | 0.714 | air | 4 in the patent, asphere |
| 6 | 32.387 | 0.35 | 1.67 / 19.39 | 5 in the patent, element 3, asphere |
| 7 | 11.183 | 0.034 | air | 6 in the patent, asphere |
| 8 | 21.602 | 0.741 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | -15.831 | 0.554 | air | 8 in the patent, asphere |
| 10 | 5.857 | 0.461 | 1.64 / 23.54 | 9 in the patent, element 5, asphere |
| 11 | 4.06 | 0.273 | air | 10 in the patent, asphere |
| 12 | 2.886 | 0.574 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | 9.668 | 1.235 | air | 12 in the patent, asphere |
| 14 | -8.837 | 0.695 | 1.5444 / 55.82 | 13 in the patent, element 7, asphere |
| 15 | 4.023 | 0.585 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.062 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.30908 | -1.9885E-03 | 4.6077E-04 | -9.4815E-04 | 7.3805E-04 | -3.6634E-04 | 1.1105E-04 | -2.0494E-05 |
| 3 | -21.759 | -4.7544E-03 | 1.0962E-03 | 2.8535E-04 | -3.2604E-04 | 1.5194E-04 | -4.5596E-05 | 8.4249E-06 |
| 4 | 8.2123 | -1.8258E-02 | 3.0331E-03 | 6.1176E-04 | -2.8613E-04 | -9.7112E-05 | 9.9371E-05 | -3.2149E-05 |
| 5 | 6.3313 | -1.1287E-02 | 1.8045E-03 | 4.912E-04 | 4.494E-04 | -9.5368E-04 | 6.0136E-04 | -1.9534E-04 |
| 6 | -99.589 | -2.1515E-02 | 1.7095E-04 | -3.378E-03 | 3.7976E-03 | -2.8618E-03 | 1.3829E-03 | -4.1181E-04 |
| 7 | -159.14 | -2.044E-02 | 2.0375E-02 | -3.146E-02 | 2.1843E-02 | -8.5027E-03 | 1.9652E-03 | -2.6678E-04 |
| 8 | 96.336 | -2.8285E-02 | 4.2069E-02 | -5.253E-02 | 3.6828E-02 | -1.5455E-02 | 4.0235E-03 | -6.4239E-04 |
| 9 | -94.348 | -2.2275E-02 | 9.6162E-03 | -7.4455E-03 | 4.0398E-03 | -1.406E-03 | 3.0397E-04 | -3.8583E-05 |
| 10 | -67.813 | -1.269E-03 | -4.3166E-03 | 6.1021E-03 | -5.0922E-03 | 2.3016E-03 | -6.2381E-04 | 1.0126E-04 |
| 11 | -26.07 | -3.5781E-02 | 2.0202E-02 | -8.1474E-03 | 1.9995E-03 | -3.0973E-04 | 2.885E-05 | -1.3946E-06 |
| 12 | -7.1794 | -1.7735E-02 | 5.9425E-03 | -2.9992E-03 | 8.8754E-04 | -2.1151E-04 | 3.6617E-05 | -4.0059E-06 |
| 13 | -81.174 | 1.6805E-02 | -1.0638E-02 | 3.4717E-03 | -9.4574E-04 | 1.7657E-04 | -2.1077E-05 | 1.535E-06 |
| 14 | 1.7973 | -4.6922E-02 | 1.1625E-02 | -1.9791E-03 | 2.5126E-04 | -2.1491E-05 | 1.1821E-06 | -4.0108E-08 |
| 15 | -22.226 | -1.8006E-02 | 2.6782E-03 | -2.5955E-04 | 1.0137E-05 | 4.4993E-07 | -6.9147E-08 | 3.1531E-09 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.1069E-06 | -9.51E-08 |
| 3 | -8.6025E-07 | 3.6281E-08 |
| 4 | 5.0235E-06 | -3.177E-07 |
| 5 | 3.2851E-05 | -2.2704E-06 |
| 6 | 6.9337E-05 | -5.0046E-06 |
| 7 | 2.0652E-05 | -7.9631E-07 |
| 8 | 5.8274E-05 | -2.3281E-06 |
| 9 | 2.3417E-06 | -2.245E-08 |
| 10 | -9.1255E-06 | 3.508E-07 |
| 11 | 1.5929E-08 | 8.6528E-10 |
| 12 | 2.4078E-07 | -5.9534E-09 |
| 13 | -6.1704E-08 | 1.0435E-09 |
| 14 | 7.6596E-10 | -6.3135E-12 |
| 15 | -6.4698E-11 | 4.9634E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.724 | mm | 0.0269 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.5 deg | 6.129 | mm | 0.123 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 5.76929): model chief ray fails near 40 deg (the program's
  4.98 is not the chief ray); extrapolation from 38 deg (5.41) is consistent with 6.129;
  coefficients match TABLE 14.
