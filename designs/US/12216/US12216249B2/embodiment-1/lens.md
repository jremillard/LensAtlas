# Camera lens, 6 elements, 5.55 mm

- lens: US12216249B2/embodiment-1
- source: US12216249B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.55
- f_number: not given
- half_field_deg: 43.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens including six
lenses of +-+-+-or +++-+-refractive powers". It has 6 elements and 12 aspheric surfaces. The focal
length is 5.55 mm, with a half field of 43.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.4451 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 43.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0834 | 0.7857 | 1.55 / 56.1 | element 1, asphere |
| 2 | 6.9125 | 0.1546 | air | asphere |
| 3 | 16.0594 | 0.32 | 1.68 / 19.2 | element 2, asphere |
| 4 | 6.0822 | 0.3555 | air | asphere |
| 5 | -147.0474 | 0.52 | 1.57 / 37.3 | element 3, asphere |
| 6 | -6.0814 | 0.4247 | air | asphere |
| 7 | -2.2964 | 0.38 | 1.67 / 20.4 | element 4, asphere |
| 8 | -4.0383 | 0.3121 | air | asphere |
| 9 | 3.4618 | 0.6658 | 1.55 / 56.1 | element 5, asphere |
| 10 | 376.7872 | 0.8777 | air | asphere |
| 11 | 6.2525 | 0.5478 | 1.55 / 56.1 | element 6, asphere |
| 12 | 1.8554 | 0.6524 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 |  |
| 14 | infinity | 0.314 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0.0057683 | -0.036755 | 0.2136 | -0.75613 | 1.7743 | -2.8487 | 3.173 |
| 2 | 0 | -0.027663 | 0.020779 | -0.070017 | 0.21817 | -0.41664 | 0.46512 | -0.25122 |
| 3 | 0 | -0.044408 | -0.026205 | 0.38534 | -1.5779 | 4.1503 | -7.3563 | 8.9345 |
| 4 | 0 | -0.033917 | 0.087111 | -0.32831 | 1.1062 | -2.2786 | 2.7384 | 1.4673 |
| 5 | 0 | -0.04234 | -0.053996 | 0.22875 | -0.83317 | 2.1236 | -3.8546 | 4.9461 |
| 6 | 0 | -0.03101 | -0.051976 | 0.11522 | -0.20009 | 0.20173 | -0.039252 | -0.18634 |
| 7 | 0 | 0.015746 | -0.079373 | 0.0079983 | 0.4525 | -1.2119 | 1.7583 | -1.6383 |
| 8 | 0 | -0.011024 | -0.13189 | 0.26536 | -0.30773 | 0.25924 | -0.16011 | 0.071408 |
| 9 | 0 | -0.0069883 | -0.10888 | 0.14524 | -0.12404 | 0.073948 | -0.031171 | 0.0092829 |
| 10 | 0 | 0.033717 | -0.073109 | 0.056026 | -0.029014 | 0.010147 | -0.0021845 | 2.1581E-04 |
| 11 | 0 | -0.13521 | -0.0024065 | 0.025997 | -0.013223 | 0.0038425 | -7.3819E-04 | 9.74E-05 |
| 12 | -0.9704 | -0.1545 | 0.047899 | -0.011729 | 0.0023092 | -3.4491E-04 | 3.5095E-05 | -2.0268E-06 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -2.4469 | 1.2798 |
| 2 | -0.034188 | 0.14517 |
| 3 | -7.4473 | 4.1884 |
| 4 | -0.6392 | 1.639 |
| 5 | -4.4362 | 2.7152 |
| 6 | 0.27537 | -0.19277 |
| 7 | 1.019 | -0.42133 |
| 8 | -0.022595 | 0.0049338 |
| 9 | -0.0019366 | 2.7617E-04 |
| 10 | 1.4887E-05 | -7.2165E-06 |
| 11 | -8.8876E-06 | 5.5224E-07 |
| 12 | 1.8741E-08 | 6.1275E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.55 | mm | 0.0222 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 5.4972). The
  patent means something else, or the number was misread.
- Field: calculated from the printed f × tan(Semi-FOV) = 5.20 mm.
- The aspheric table was missing here and was added from the text of the patent.
- Minus sign: the text prints A4 of surface 3 as +4.4408E-02. With -4.4408E-02 real rays reach one
  focus up to f/4 (within 0.004 mm, 0.24 mm as printed), so the text has lost the minus sign.
- Beyond about f/3 real rays miss the focus. The table probably lacks terms above A20.
