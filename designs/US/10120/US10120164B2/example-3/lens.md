# Miniature camera lens, 5 elements, 6.08 mm, f/2.6

- lens: US10120164B2/example-3
- source: US10120164B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.08
- f_number: 2.6
- half_field_deg: 20.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Imaging lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 6.08 mm at f/2.6, with a half field
of 20.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0709 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5873 | 0.8361 | 1.54 / 56.1 | element 1, asphere |
| 2 | -14.7828 | 0.1418 | air | asphere |
| 3 | -7.664 | 0.2534 | 1.64 / 23.5 | element 2, asphere |
| 4 | 3.9937 | 1.0644 | air | asphere |
| 5 | 7.6019 | 0.306 | 1.64 / 23.5 | element 3, asphere |
| 6 | -7.4497 | 0.0758 | air | asphere |
| 7 | -2.7102 | 0.24 | 1.54 / 56.1 | element 4, asphere |
| 8 | 62.7532 | 0.973 | air | asphere |
| 9 | -5.915 | 0.8894 | 1.54 / 56.1 | element 5, asphere |
| 10 | -189.7707 | 0.4844 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 |  |
| 12 | infinity | 0.2076 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.3338 | 1.1225E-02 | 1.6558E-03 | 9.4999E-03 | -9.4671E-03 | 3.9635E-03 | 1.1822E-03 | -1.2047E-03 |
| 2 | 0.1118 | -2.0278E-02 | 6.8305E-02 | -7.6622E-02 | 5.2327E-02 | -3.0432E-02 | 1.5231E-02 | -3.9067E-03 |
| 3 | 48.3971 | -5.5093E-02 | 2.0505E-01 | -1.9175E-01 | 3.6162E-02 | 1.3195E-01 | -1.2802E-01 | 4.2721E-02 |
| 4 | -48.6876 | 4.4541E-02 | 2.3135E-02 | 1.1371E-01 | -3.7603E-01 | 5.9458E-01 | -4.5631E-01 | 1.5098E-01 |
| 5 | -41.7534 | -1.4148E-01 | -2.8639E-01 | 5.3841E-01 | -1.1108E+00 | 1.2023E+00 | -3.9545E-01 | -1.0943E-01 |
| 6 | 32.5708 | 4.3236E-02 | -7.3979E-01 | 1.3601E+00 | -1.5481E+00 | 1.2427E+00 | -6.1655E-01 | 1.1745E-01 |
| 7 | -30.3428 | 1.2355E-01 | -6.1948E-01 | 1.2618E+00 | -1.1382E+00 | 4.494E-01 | -3.5113E-02 | -2.2379E-02 |
| 8 | -99.9409 | 1.0372E-01 | -2.9789E-01 | 6.7055E-01 | -9.5194E-01 | 8.1013E-01 | -3.7262E-01 | 7.051E-02 |
| 9 | -8.7731 | -7.3339E-02 | -3.5514E-02 | 5.2421E-02 | -4.4522E-02 | 2.0518E-02 | -4.7744E-03 | 5.4684E-04 |
| 10 | 46.2104 | -4.0084E-02 | -3.2465E-02 | 3.0579E-02 | -1.6091E-02 | 4.8954E-03 | -8.1165E-04 | 5.5324E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.08 | mm | 0.18 | printed | lens table of Example 3 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.67 | mm | 0.0214 | printed | lens table of Example 3 in text.md |
| f_element2 | focal length of element 2 in air |  | -4.04 | mm | 0.0323 | printed | lens table of Example 3 in text.md |
| f_element3 | focal length of element 3 in air |  | 5.88 | mm | 0.047 | printed | lens table of Example 3 in text.md |
| f_element4 | focal length of element 4 in air |  | -4.75 | mm | 0.038 | printed | lens table of Example 3 in text.md |
| f_element5 | focal length of element 5 in air |  | -11.2 | mm | 0.0896 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element1` (calculated
  2.70283), `f_element4` (calculated -4.80493), `f_element5` (calculated -11.3253). The patent means
  something else, or the number was misread.
- Focal length: the table gives 6.224 mm and the patent prints 6.08. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
- The F-number was added in the second check from the text of the patent.
