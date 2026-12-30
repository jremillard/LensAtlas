# Miniature camera lens, 5 elements, 5.19 mm

- lens: US12044826B2/embodiment-3
- source: US12044826B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.19
- f_number: 2.02
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly having specified relationship of focal length to field of view". It has 5 elements and 10
aspheric surfaces. The focal length is 5.19 mm, with a half field of 40.8 degrees.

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
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4243 | air | 0 in the patent, stop |
| 2 | 1.9925 | 0.7035 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 8.7275 | 0.1608 | air | 2 in the patent, asphere |
| 4 | 10.8999 | 0.263 | 1.67 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 4.1341 | 0.5505 | air | 4 in the patent, asphere |
| 6 | -16.9244 | 0.6135 | 1.57 / 38 | 5 in the patent, element 3, asphere |
| 7 | -7.2243 | 0.824 | air | 6 in the patent, asphere |
| 8 | 9.7352 | 0.7344 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -5.2667 | 1.0895 | air | 8 in the patent, asphere |
| 10 | -1.756 | 0.4 | 1.54 / 55.9 | 9 in the patent, element 5, asphere |
| 11 | -589.7109 | 0.2747 | air | 10 in the patent, asphere |
| 12 | infinity | 0.2963 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.2299 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.1666 | 4.2634E-03 | 4.3203E-03 | -6.7179E-03 | 1.1058E-02 | -1.1084E-02 | 7.2856E-03 | -3.5303E-03 |
| 3 | 11.5647 | -3.2952E-02 | 2.1367E-02 | -1.6887E-02 | 3.0235E-02 | -5.7685E-02 | 7.2238E-02 | -5.5387E-02 |
| 4 | 60.4234 | -6.109E-02 | 5.3677E-02 | 5.6781E-03 | -7.7984E-02 | 1.415E-01 | -1.5966E-01 | 1.1304E-01 |
| 5 | 8.2079 | -3.7403E-02 | 5.3245E-02 | -4.7809E-02 | 1.6208E-01 | -4.2082E-01 | 6.1975E-01 | -5.1928E-01 |
| 6 | 99 | -5.5091E-02 | 5.7193E-03 | -2.8144E-02 | 6.3125E-02 | -1.0533E-01 | 1.0126E-01 | -5.1896E-02 |
| 7 | 16.5401 | -4.5913E-02 | -1.1094E-02 | 4.3449E-02 | -9.7687E-02 | 1.2504E-01 | -9.7741E-02 | 4.598E-02 |
| 8 | -54.3418 | -5.2874E-03 | -7.475E-03 | 6.8537E-03 | -7.0533E-03 | 3.6809E-03 | -1.0805E-03 | 1.8294E-04 |
| 9 | -0.408 | 1.1685E-02 | -9.2207E-03 | 7.9943E-03 | -5.9421E-03 | 2.3824E-03 | -5.2122E-04 | 6.4028E-05 |
| 10 | -6.5322 | -8.7255E-02 | 3.7498E-02 | -1.502E-02 | 4.6126E-03 | -8.6859E-04 | 9.8214E-05 | -6.5687E-06 |
| 11 | -99 | 9.9166E-03 | -1.3672E-02 | 4.9745E-03 | -1.0888E-03 | 1.5902E-04 | -1.5697E-05 | 9.9399E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.2177E-03 | -2.2342E-04 |
| 3 | 2.3496E-02 | -4.2289E-03 |
| 4 | -4.4835E-02 | 7.4838E-03 |
| 5 | 2.3371E-01 | -4.3813E-02 |
| 6 | 1.0869E-02 | 2.6386E-04 |
| 7 | -1.2002E-02 | 1.3458E-03 |
| 8 | -1.6534E-05 | 6.1629E-07 |
| 9 | -4.189E-06 | 1.1436E-07 |
| 10 | 2.403E-07 | -3.71E-09 |
| 11 | -3.5839E-08 | 5.5252E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.19 | mm | 0.151 | printed | text of the example in text.md |
| f_element1 | focal length of element 1 in air |  | 4.56 | mm | 0.0365 | printed | lens table of Embodiment 3 in text.md |
| f_element2 | focal length of element 2 in air |  | -9.99 | mm | 0.0799 | printed | lens table of Embodiment 3 in text.md |
| f_element3 | focal length of element 3 in air |  | 21.6 | mm | 0.173 | printed | lens table of Embodiment 3 in text.md |
| f_element4 | focal length of element 4 in air |  | 6.37 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_element5 | focal length of element 5 in air |  | -3.28 | mm | 0.0262 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  -10.098). The patent means something else, or the number was misread.
- Focal length: the table gives 5.074 mm and the patent prints 5.19. The indices are printed with
  two decimals only, which explains the difference. The tolerance of the expected value is wide
  enough for this.
- The patent prints A10 of surface 9 as 5.9421E-03. With -0.0059421 the image of a point is about
  6.3 um wide per mm of focal length in place of more than 200, so the printed number is a misprint.
  The table has the corrected number.
