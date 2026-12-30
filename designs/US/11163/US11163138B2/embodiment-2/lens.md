# Miniature camera lens, 6 elements, 3.549 mm, f/2

- lens: US11163138B2/embodiment-2
- source: US11163138B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.549
- f_number: 2
- half_field_deg: 39.685
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
comprising six lenses of −+++−+ refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.549 mm at f/2, with a half field of 39.685 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.12 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.685 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.769 | 0.215 | 1.6713 / 19.24 | element 1, asphere |
| 2 | 1.28 | 0.042 | air | asphere |
| 3 | 1.435 | 0.561 | 1.5445 / 55.99 | element 2, asphere |
| 4 | 7.901 | 0.155 | air | asphere |
| 5 | 2.049 | 0.251 | 1.4875 / 70.24 | element 3, asphere |
| 6 | 2.732 | 0.372 | air | asphere |
| 7 | -3.859 | 0.352 | 1.7972 / 41.14 | element 4, asphere |
| 8 | -2.39 | 0.395 | air | asphere |
| 9 | -0.743 | 0.222 | 1.6613 / 20.37 | element 5, asphere |
| 10 | -1.051 | 0.035 | air | asphere |
| 11 | 1.487 | 0.981 | 1.5352 / 56.09 | element 6, asphere |
| 12 | 1.391 | 0.81 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.3445E-01 | -1.0907E-01 | 6.0514E-02 | -7.8145E-02 | -6.3322E-03 | 1.6538E-02 | 3.6445E-02 | -7.0730E-02 |
| 2 | -2.6483E-00 | -1.2656E-01 | 2.0772E-01 | -1.2512E-01 | -3.4043E-01 | 2.1742E-01 | 6.0626E-01 | -4.9017E-01 |
| 3 | 7.5960E-01 | -2.1744E-01 | 2.2067E-01 | -2.3524E-01 | -1.5391E-01 | 1.6140E-01 | 2.4376E-01 | -2.0536E-01 |
| 4 | -3.5000E-02 | -1.2475E-01 | 6.4846E-03 | -1.6541E-03 | 4.9310E-03 | -4.5163E-02 | -4.0953E-02 | 9.9215E-02 |
| 5 | -4.9412E-00 | -1.9976E-01 | -6.4359E-03 | -1.0233E-01 | 1.0649E-01 | 7.1316E-02 | -1.0957E-01 | 7.2995E-02 |
| 6 | -7.9502E-01 | -9.1320E-02 | -1.2363E-01 | 1.2932E-02 | 9.3372E-02 | -2.0412E-02 | -9.7123E-02 | 8.5603E-02 |
| 7 | 0.0000E-00 | -1.4344E-01 | 1.3053E-02 | -4.6723E-02 | -1.6357E-02 | 4.4476E-02 | 6.3541E-02 | -3.4556E-02 |
| 8 | 2.9082E-00 | -1.0289E-01 | 2.5967E-02 | 1.1570E-02 | -1.2355E-02 | 1.6103E-02 | 1.2160E-02 | 1.2334E-03 |
| 9 | -4.6749E-00 | -4.5931E-02 | -1.6602E-02 | -1.3170E-02 | 1.1133E-02 | 1.3863E-03 | -4.6093E-03 | -6.1756E-04 |
| 10 | -4.9252E-00 | 1.3690E-02 | -2.3572E-02 | 1.5267E-03 | 1.2735E-03 | 6.4094E-04 | 2.9433E-04 | -2.0919E-04 |
| 11 | -1.3218E-01 | -1.0337E-01 | 1.6917E-02 | 3.0557E-04 | -6.2742E-05 | -1.2232E-05 | -1.0727E-05 | 1.5639E-08 |
| 12 | -6.1717E-00 | -4.4171E-02 | 9.2034E-03 | -1.6257E-03 | 1.2235E-04 | -2.1053E-05 | -6.3081E-07 | 5.0901E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.549 | mm | 0.0142 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Some aspheric terms were missing or misread in the file. All are now those of the patent.
- **Doubtful: the aspheric terms.** With the printed numbers rays do not meet in a sharp point at
  the printed F-number. One of the terms is probably misprinted, but no single change was proven.
  The numbers are as printed.
