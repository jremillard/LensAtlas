# Miniature camera lens, 6 elements

- lens: US11550131B2/example-3
- source: US11550131B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Imaging apparatus and
electronic device". It has 6 elements and 12 aspheric surfaces. The patent prints no focal length; the table gives 4.679 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3675 | air | 0 in the patent, stop |
| 2 | 2.1543 | 0.4778 | 1.54 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 3.1467 | 0.197 | air | 2 in the patent, asphere |
| 4 | 3.8436 | 0.6498 | 1.54 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | -9.9299 | 0.033 | air | 4 in the patent, asphere |
| 6 | 9.8047 | 0.253 | 1.67 / 19.4 | 5 in the patent, element 3, asphere |
| 7 | 3.2176 | 0.4053 | air | 6 in the patent, asphere |
| 8 | 45.793 | 0.4334 | 1.58 / 28.4 | 7 in the patent, element 4, asphere |
| 9 | -10.3081 | 0.3516 | air | 8 in the patent, asphere |
| 10 | -177.996 | 0.917 | 1.54 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -24.0436 | 0.1242 | air | 10 in the patent, asphere |
| 12 | 2.4688 | 0.7778 | 1.54 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.5489 | 0.5206 | air | 12 in the patent, asphere |
| 14 | infinity | 0.1283 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.6161 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -9.9987 | 1.067E-01 | -1.0027E-01 | 7.5286E-02 | -4.541E-02 | 1.4623E-02 | -1.82E-03 | 0 |
| 3 | -5.8312 | -8.69E-03 | -1.946E-02 | -8.91E-03 | 1.1026E-02 | -2.03E-03 | 0 | 0 |
| 4 | -7.4169 | -2.81E-03 | -1.123E-02 | -1.729E-02 | 2.2708E-02 | -5.95E-03 | 0 | 0 |
| 5 | 2.2405 | 7.402E-03 | -4.053E-02 | 3.8945E-02 | -2.747E-02 | 1.0862E-02 | -1.8E-03 | 0 |
| 6 | -26.2678 | -3.838E-02 | 3.581E-03 | 3.4745E-02 | -5.332E-02 | 2.836E-02 | -4.85E-03 | 0 |
| 7 | -7.8806 | -3.14E-02 | 4.7962E-02 | -3.221E-02 | 1.3752E-02 | -5.97E-03 | 2.002E-03 | 0 |
| 8 | 8 | -1.72E-02 | -4.425E-02 | 5.6546E-02 | -3.03E-02 | 8.8E-03 | -1.7E-03 | 1.96E-04 |
| 9 | -40.5127 | 1.8217E-02 | -1.3456E-01 | 1.302E-01 | -7.27E-02 | 2.7363E-02 | -6.21E-03 | 6.35E-04 |
| 10 | 0 | 1.4697E-01 | -2.4683E-01 | 1.4191E-01 | -4.71E-02 | 8.682E-03 | -8.2038E-04 | 2.92E-05 |
| 11 | 0 | 1.7443E-01 | -1.3815E-01 | 5.3624E-02 | -1.207E-02 | 1.574E-03 | -1.2074E-04 | 5.39E-06 |
| 12 | -2.3989 | -9.682E-02 | 1.3381E-02 | 2.0203E-02 | -2.026E-02 | 9.04E-03 | -2.2151E-03 | 3.01E-04 |
| 13 | -5.0861 | -5.227E-02 | 1.3705E-02 | -1.43E-03 | -8.2E-04 | 3.7E-04 | -6.6744E-05 | 6.17E-06 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 6.1342E-07 |
| 11 | -1.2952E-07 |
| 12 | -2.0965E-05 |
| 13 | -2.849E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface with power |  | 4.61 | mm | 0.0184 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.2919). The
  patent means something else, or the number was misread.
- Focal length: 4.679 mm follows from the table.
