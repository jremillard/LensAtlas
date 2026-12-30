# Miniature camera lens, 5 elements, 5.12 mm

- lens: US12044826B2/embodiment-4
- source: US12044826B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.12
- f_number: 2.03
- half_field_deg: 41.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly having specified relationship of focal length to field of view". It has 5 elements and 10
aspheric surfaces. The focal length is 5.12 mm, with a half field of 41.6 degrees.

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
- Half field: 41.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4458 | air | 0 in the patent, stop |
| 2 | 1.9498 | 0.7148 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 8.2074 | 0.1433 | air | 2 in the patent, asphere |
| 4 | 9.9354 | 0.298 | 1.67 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 3.977 | 0.4603 | air | 4 in the patent, asphere |
| 6 | -18.5039 | 0.685 | 1.57 / 38 | 5 in the patent, element 3, asphere |
| 7 | -7.5622 | 0.6441 | air | 6 in the patent, asphere |
| 8 | 6.0828 | 0.7485 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 875.7136 | 0.7743 | air | 8 in the patent, asphere |
| 10 | 4.447 | 0.6 | 1.54 / 55.9 | 9 in the patent, element 5, asphere |
| 11 | 1.5623 | 0.4101 | air | 10 in the patent, asphere |
| 12 | infinity | 0.2963 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.3653 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.2421 | 3.4872E-03 | 8.5343E-03 | -2.1075E-02 | 3.753E-02 | -4.3258E-02 | 3.2475E-02 | -1.61E-02 |
| 3 | 1.6307 | -4.3664E-02 | 3.0848E-02 | -3.3931E-02 | 9.2855E-02 | -1.9822E-01 | 2.5042E-01 | -1.8533E-01 |
| 4 | 54.6708 | -7.107E-02 | 6.435E-02 | -4.7786E-03 | -3.4305E-02 | 2.8683E-02 | -5.1876E-03 | -6.4162E-03 |
| 5 | 8.336 | -4.0933E-02 | 6.1456E-02 | -6.965E-02 | 2.5299E-01 | -6.44E-01 | 9.4218E-01 | -7.9664E-01 |
| 6 | -97.3288 | -5.8207E-02 | -1.0036E-02 | 6.0394E-02 | -1.8133E-01 | 3.0597E-01 | -3.3145E-01 | 2.3104E-01 |
| 7 | 12.9965 | -5.3932E-02 | -1.3775E-02 | 6.2168E-02 | -1.4098E-01 | 1.8423E-01 | -1.4678E-01 | 7.0206E-02 |
| 8 | -46.8038 | 7.1191E-03 | -1.8816E-02 | 1.0849E-02 | -7.2176E-03 | 3.1679E-03 | -8.5647E-04 | 1.375E-04 |
| 9 | -99 | -6.903E-03 | 9.4508E-03 | -6.3577E-03 | 1.8703E-03 | -2.6768E-04 | 1.4772E-05 | 6.8538E-07 |
| 10 | -45.332 | -1.2962E-01 | 4.0872E-02 | -8.2904E-03 | 1.4665E-03 | -2.0984E-04 | 2.0765E-05 | -1.2798E-06 |
| 11 | -6.321 | -5.7281E-02 | 1.7706E-02 | -3.9644E-03 | 5.6058E-04 | -4.3163E-05 | 7.5134E-07 | 1.3764E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 4.8563E-03 | -6.9837E-04 |
| 3 | 7.4496E-02 | -1.2604E-02 |
| 4 | 4.7864E-03 | -1.1998E-03 |
| 5 | 3.6589E-01 | -7.0666E-02 |
| 6 | -9.5599E-02 | 1.8312E-02 |
| 7 | -1.8547E-02 | 2.0894E-03 |
| 8 | -1.1391E-05 | 3.4621E-07 |
| 9 | -1.2761E-07 | 4.7025E-09 |
| 10 | 4.3819E-08 | -6.3446E-10 |
| 11 | -9.9537E-09 | 2.066E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.12 | mm | 0.143 | printed | text of the example in text.md |
| f_element1 | focal length of element 1 in air |  | 4.5 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_element2 | focal length of element 2 in air |  | -9.99 | mm | 0.0799 | printed | lens table of Embodiment 4 in text.md |
| f_element3 | focal length of element 3 in air |  | 21.92 | mm | 0.175 | printed | lens table of Embodiment 4 in text.md |
| f_element4 | focal length of element 4 in air |  | 11.22 | mm | 0.0898 | printed | lens table of Embodiment 4 in text.md |
| f_element5 | focal length of element 5 in air |  | -4.84 | mm | 0.0387 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  -10.1004). The patent means something else, or the number was misread.
- Focal length: the table gives 5.010 mm and the patent prints 5.12. The indices are printed with
  two decimals only, which explains the difference. The tolerance of the expected value is wide
  enough for this.
