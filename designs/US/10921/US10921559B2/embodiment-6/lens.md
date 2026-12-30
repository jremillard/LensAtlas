# Miniature camera lens, 5 elements, 4.15 mm, f/1.36

- lens: US10921559B2/embodiment-6
- source: US10921559B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.15
- f_number: 1.36
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Camera lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 4.15 mm at f/1.36.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.45 | air | 0 in the patent, stop |
| 2 | 2.6923 | 0.7182 | 1.85 / 40.6 | 1 in the patent, element 1, asphere |
| 3 | 5.1725 | 0.6143 | air | 2 in the patent, asphere |
| 4 | -126.081 | 0.6588 | 1.53 / 55.8 | 3 in the patent, element 2, asphere |
| 5 | -51.0563 | 0.2615 | air | 4 in the patent, asphere |
| 6 | 17.5198 | 0.425 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | 3.9829 | 0.1587 | air | 6 in the patent, asphere |
| 8 | 2.7851 | 0.6981 | 1.53 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | -2.6451 | 0.715 | air | 8 in the patent, asphere |
| 10 | -1.6751 | 0.4704 | 1.53 / 55.8 | 9 in the patent, element 5, asphere |
| 11 | -82.0468 | 0.05 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.52 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.2814 | 7.3799E-03 | 2.4893E-03 | -1.6861E-03 | 2.8E-04 | 1.091E-04 | -3.6239E-05 | -9.0662E-06 |
| 3 | 0 | 9.4031E-04 | -6.6069E-03 | 4.9252E-03 | -2.6603E-03 | 2.539E-04 | 0 | 0 |
| 4 | 0 | 9.5265E-04 | -9.5815E-02 | 1.3691E-01 | -1.2618E-01 | 6.2684E-02 | -1.5418E-02 | 1.2432E-03 |
| 5 | 99.5331 | -4.5325E-03 | -8.3016E-03 | -2.3432E-02 | 2.3604E-02 | -1.3308E-02 | 3.8596E-03 | -4.5369E-04 |
| 6 | 0 | -2.3265E-02 | 4.4086E-02 | -5.9364E-02 | 3.6741E-02 | -1.2658E-02 | 1.5945E-03 | 0 |
| 7 | 0 | -1.9837E-01 | 2.83E-01 | -3.5992E-01 | 2.9724E-01 | -1.6084E-01 | 5.708E-02 | -1.3074E-02 |
| 8 | 0 | -1.4764E-01 | 1.5332E-01 | -1.6266E-01 | 1.006E-01 | -3.6619E-02 | 7.0344E-03 | -5.4492E-04 |
| 9 | -0.0652 | 2.9384E-02 | -5.3307E-03 | 7.0251E-05 | 1.6645E-04 | 2.4458E-05 | -6.7553E-06 | 0 |
| 10 | -1.1353 | 2.1522E-02 | 6.6265E-04 | -6.3204E-05 | -1.1279E-05 | 8.1851E-07 | 0 | 0 |
| 11 | 0 | 1.5191E-03 | 1.174E-03 | -6.7346E-04 | 8.7332E-05 | -5.0294E-06 | 1.2242E-07 | 0 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 1.7694E-03 | -1.0568E-04 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.15 | mm | 0.085 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 4.088 mm and the patent prints 4.15. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
- The F-number was added in the second check from the text of the patent. The F-number is f/EPD in
  Table 19.
