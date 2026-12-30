# Miniature camera lens, 5 elements, 5.08 mm

- lens: US12044826B2/embodiment-9
- source: US12044826B2
- example: Embodiment 9, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.08
- f_number: 2.03
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly having specified relationship of focal length to field of view". It has 5 elements and 10
aspheric surfaces. The focal length is 5.08 mm, with a half field of 41.5 degrees.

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
| 1 | infinity | -0.4504 | air | 0 in the patent, stop |
| 2 | 1.9508 | 0.7972 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 7.0264 | 0.0813 | air | 2 in the patent, asphere |
| 4 | 8.3679 | 0.24 | 1.67 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 5.1135 | 0.5771 | air | 4 in the patent, asphere |
| 6 | -10.5551 | 0.6318 | 1.57 / 38 | 5 in the patent, element 3, asphere |
| 7 | -11.7136 | 0.5474 | air | 6 in the patent, asphere |
| 8 | 52.9457 | 0.9425 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -3.2276 | 0.6024 | air | 8 in the patent, asphere |
| 10 | 18.9845 | 0.6 | 1.54 / 55.9 | 9 in the patent, element 5, asphere |
| 11 | 1.6855 | 0.4344 | air | 10 in the patent, asphere |
| 12 | infinity | 0.2963 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.3896 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.2268 | 4.598E-03 | 5.4045E-03 | -2.9469E-03 | -9.9622E-03 | 2.9034E-02 | -3.608E-02 | 2.379E-02 |
| 3 | -6.5933 | -4.7877E-02 | 2.3138E-02 | -1.0586E-03 | -9.6526E-03 | 1.235E-02 | -1.4383E-02 | 9.1939E-03 |
| 4 | 48.5893 | -7.2638E-02 | 5.8635E-02 | -5.3583E-02 | 1.8295E-01 | -4.5383E-01 | 6.4937E-01 | -5.4594E-01 |
| 5 | 11.3896 | -2.3086E-02 | 1.7056E-02 | 1.2245E-01 | -3.6737E-01 | 6.4674E-01 | -7.2049E-01 | 5.015E-01 |
| 6 | 28.4398 | -4.3417E-02 | -7.2619E-02 | 2.6296E-01 | -6.5055E-01 | 1.0378E+00 | -1.0705E+00 | 6.8573E-01 |
| 7 | -18.77 | -4.2556E-02 | -2.4859E-02 | 2.8714E-02 | -2.2327E-02 | 7.087E-03 | 3.3497E-03 | -4.0035E-03 |
| 8 | -99 | 4.2423E-03 | -3.0502E-02 | 1.8245E-02 | -8.7842E-03 | 1.8242E-03 | 2.39E-04 | -2.3246E-04 |
| 9 | -1.1709 | 2.3897E-02 | -2.3204E-02 | 1.3251E-02 | -5.1488E-03 | 1.1897E-03 | -1.3276E-04 | 2.4101E-06 |
| 10 | -97.7703 | -1.3578E-01 | 3.7593E-02 | -4.6005E-03 | 2.2472E-04 | 1.0651E-05 | -2.2753E-06 | 1.4426E-07 |
| 11 | -5.9734 | -6.1619E-02 | 2.0342E-02 | -4.9126E-03 | 8.3616E-04 | -9.691E-05 | 7.2553E-06 | -3.287E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -8.2671E-03 | 1.1703E-03 |
| 3 | -1.3835E-03 | -5.9005E-04 |
| 4 | 2.5307E-01 | -5.045E-02 |
| 5 | -1.9626E-01 | 3.3145E-02 |
| 6 | -2.4654E-01 | 3.8235E-02 |
| 7 | 1.4686E-03 | -1.8614E-04 |
| 8 | 5.4079E-05 | -4.4312E-06 |
| 9 | 7.3473E-07 | -4.4168E-08 |
| 10 | -4.3758E-09 | 5.3481E-11 |
| 11 | 8.0808E-09 | -8.1763E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.08 | mm | 0.115 | printed | text of the example in text.md |
| f_element1 | focal length of element 1 in air |  | 4.69 | mm | 0.0375 | printed | lens table of Embodiment 9 in text.md |
| f_element2 | focal length of element 2 in air |  | -20 | mm | 0.16 | printed | lens table of Embodiment 9 in text.md |
| f_element3 | focal length of element 3 in air |  | -233.31 | mm | 1.87 | printed | lens table of Embodiment 9 in text.md |
| f_element4 | focal length of element 4 in air |  | 5.61 | mm | 0.0449 | printed | lens table of Embodiment 9 in text.md |
| f_element5 | focal length of element 5 in air |  | -3.49 | mm | 0.0279 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element1` (calculated
  4.65095), `f_element2` (calculated -20.2224), `f_element4` (calculated 5.56431). The patent means
  something else, or the number was misread.
- Focal length: the table gives 4.992 mm and the patent prints 5.08. The indices are printed with
  two decimals only, which explains the difference. The tolerance of the expected value is wide
  enough for this.
- The patent prints A14 of surface 6 as 1.0705E+00. With -1.0705 the image of a point is about 5.3
  um wide per mm of focal length in place of 195, so the printed number is a misprint. The table has
  the corrected number.
