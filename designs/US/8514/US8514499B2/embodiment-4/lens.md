# Miniature camera lens, 6 elements, 5.52 mm, f/2.5

- lens: US8514499B2/embodiment-4
- source: US8514499B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.52
- f_number: 2.5
- half_field_deg: 34.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.52 mm at f/2.5, with a
half field of 34.5 degrees.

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
- Half field: 34.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.01147 | 0.681 | 1.535 / 56.3 | element 1, asphere |
| 2 | -60.1769 | 0.002 | air | asphere |
| 3 | infinity | 0.102 | air | stop |
| 4 | -56.8469 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | 5.8496 | 0.818 | air | asphere |
| 6 | -7.2506 | 0.696 | 1.544 / 55.9 | element 3, asphere |
| 7 | -10.5342 | 0.511 | air | asphere |
| 8 | -1.37609 | 0.28 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.882 | 0.05 | air | asphere |
| 10 | 5.2013 | 0.75 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.97657 | 0.408 | air | asphere |
| 12 | -8.8184 | 0.464 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.89879 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.623 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.23418 | 9.50135E-04 | -6.46013E-03 | 1.19657E-02 | -1.65436E-02 | 1.00436E-02 | -3.62938E-03 |
| 2 | -1 | -4.57747E-02 | 4.68111E-02 | -1.27142E-02 | -2.6742E-02 | 2.39372E-02 | -6.5151E-03 |
| 4 | 50 | -9.34539E-02 | 1.33853E-01 | -7.54855E-02 | 1.84707E-03 | 2.35061E-02 | -7.34566E-03 |
| 5 | -37.2848 | -3.43796E-02 | 8.42076E-02 | -5.10469E-02 | 1.48803E-02 | 4.02E-03 | -4.19098E-04 |
| 6 | -1 | -8.81044E-02 | -5.19092E-03 | -2.33371E-03 | 5.03008E-03 | -5.59321E-03 | 1.86088E-03 |
| 7 | -1 | -5.44824E-02 | -1.16818E-02 | 2.16215E-03 | 1.28034E-03 | -3.76793E-04 | -1.46178E-05 |
| 8 | -1.77852 | 1.47854E-01 | -1.86022E-01 | 1.22187E-01 | -5.88349E-02 | 1.67904E-02 | -1.99536E-03 |
| 9 | -0.474192 | 7.48663E-02 | -5.83257E-02 | 3.32244E-02 | -1.51805E-02 | 3.84141E-03 | -3.40047E-04 |
| 10 | -3.52008 | -8.86758E-02 | 4.19462E-02 | -1.40699E-02 | 2.08031E-03 | -1.47739E-04 | 4.4294E-06 |
| 11 | -8.42345 | -3.02719E-02 | 3.27576E-03 | 6.41188E-03 | -3.29038E-03 | 5.96324E-04 | -3.82576E-05 |
| 12 | -5.92639 | -3.90967E-02 | 9.24067E-03 | -7.26443E-04 | -8.44041E-08 | 3.03434E-06 | -1.3123E-07 |
| 13 | -9.35521 | -3.02174E-02 | 5.75746E-03 | -8.8099E-04 | 7.77184E-05 | -3.54631E-06 | 6.12582E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.52 | mm | 0.0221 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
